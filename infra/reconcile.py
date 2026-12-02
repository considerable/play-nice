#!/usr/bin/env python3
"""Plan and reconcile the narrowly scoped Play Nice infrastructure declaration."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_STATE = ROOT / "infra" / "state.json"
SUPPORTED_SCHEMA_VERSION = 1
COMMAND_TIMEOUT_SECONDS = 30


class ReconcileError(RuntimeError):
    pass


@dataclass(frozen=True)
class Drift:
    resource: str
    current: Any
    desired: Any


def run_json(command: list[str]) -> Any:
    try:
        result = subprocess.run(
            command,
            check=False,
            capture_output=True,
            text=True,
            timeout=COMMAND_TIMEOUT_SECONDS,
        )
    except subprocess.TimeoutExpired as exc:
        raise ReconcileError(f"command timed out ({' '.join(command)})") from exc
    if result.returncode:
        detail = result.stderr.strip() or result.stdout.strip()
        raise ReconcileError(f"command failed ({' '.join(command)}): {detail}")
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        raise ReconcileError(f"command returned invalid JSON ({' '.join(command)})") from exc


def run(command: list[str]) -> None:
    try:
        result = subprocess.run(command, check=False, timeout=COMMAND_TIMEOUT_SECONDS)
    except subprocess.TimeoutExpired as exc:
        raise ReconcileError(f"command timed out ({' '.join(command)})") from exc
    if result.returncode:
        raise ReconcileError(f"command failed ({' '.join(command)})")


def load_state(path: Path) -> dict[str, Any]:
    try:
        state = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ReconcileError(f"cannot read desired state at {path}: {exc}") from exc

    if state.get("schema_version") != SUPPORTED_SCHEMA_VERSION:
        raise ReconcileError("unsupported desired-state schema version")
    if state.get("management_mode") != "agentic_iac":
        raise ReconcileError("management_mode must be agentic_iac")

    github = state.get("github", {})
    aws = state.get("aws", {})
    records = aws.get("route53", {}).get("records", [])
    required = [
        github.get("repository"),
        github.get("sole_publisher"),
        github.get("pages", {}).get("custom_domain"),
        aws.get("account_id"),
        aws.get("route53", {}).get("hosted_zone_id"),
    ]
    if not all(required) or not records:
        raise ReconcileError("desired state is missing required GitHub or Route 53 fields")

    keys = [(record.get("name"), record.get("type")) for record in records]
    if len(keys) != len(set(keys)):
        raise ReconcileError("Route 53 record name/type pairs must be unique")
    for record in records:
        if record.get("type") not in {"A", "AAAA", "CNAME"}:
            raise ReconcileError(f"unsupported record type: {record.get('type')}")
        if not record.get("values") or not isinstance(record.get("ttl"), int):
            raise ReconcileError("each managed record needs integer ttl and nonempty values")
    return state


def require_tools() -> None:
    missing = [tool for tool in ("gh", "aws") if shutil.which(tool) is None]
    if missing:
        raise ReconcileError(f"missing required tools: {', '.join(missing)}")


def record_key(record: dict[str, Any]) -> tuple[str, str]:
    return record["Name"].lower(), record["Type"].upper()


def normalize_record(record: dict[str, Any]) -> dict[str, Any]:
    return {
        "name": record["Name"].lower(),
        "type": record["Type"].upper(),
        "ttl": record.get("TTL"),
        "values": sorted(item["Value"] for item in record.get("ResourceRecords", [])),
    }


def desired_record(record: dict[str, Any]) -> dict[str, Any]:
    return {
        "name": record["name"].lower(),
        "type": record["type"].upper(),
        "ttl": record["ttl"],
        "values": sorted(record["values"]),
    }


def collect(state: dict[str, Any]) -> dict[str, Any]:
    github = state["github"]
    repository = github["repository"]
    zone_id = state["aws"]["route53"]["hosted_zone_id"]

    user = run_json(["gh", "api", "user"])
    repo = run_json(["gh", "api", f"repos/{repository}"])
    pages = run_json(["gh", "api", f"repos/{repository}/pages"])
    identity = run_json(["aws", "sts", "get-caller-identity", "--output", "json"])
    zone = run_json(
        ["aws", "route53", "get-hosted-zone", "--id", zone_id, "--output", "json"]
    )
    record_sets = run_json(
        [
            "aws",
            "route53",
            "list-resource-record-sets",
            "--hosted-zone-id",
            zone_id,
            "--output",
            "json",
        ]
    )
    records = {record_key(item): normalize_record(item) for item in record_sets["ResourceRecordSets"]}

    return {
        "github_login": user["login"],
        "repo": repo,
        "pages": pages,
        "aws_identity": identity,
        "zone_name": zone["HostedZone"]["Name"],
        "records": records,
    }


def compare(state: dict[str, Any], live: dict[str, Any]) -> list[Drift]:
    github = state["github"]
    pages = github["pages"]
    features = github["features"]
    aws = state["aws"]
    drifts: list[Drift] = []

    checks = [
        ("github.login", live["github_login"], github["sole_publisher"]),
        ("github.visibility", live["repo"]["visibility"].lower(), github["visibility"]),
        ("github.homepage", live["repo"].get("homepage") or "", github["homepage"]),
        ("github.features.issues", live["repo"]["has_issues"], features["issues"]),
        ("github.features.discussions", live["repo"]["has_discussions"], features["discussions"]),
        ("github.features.projects", live["repo"]["has_projects"], features["projects"]),
        ("github.features.wiki", live["repo"]["has_wiki"], features["wiki"]),
        ("github.pages.branch", live["pages"]["source"]["branch"], pages["branch"]),
        ("github.pages.path", live["pages"]["source"]["path"], pages["path"]),
        ("github.pages.custom_domain", live["pages"].get("cname"), pages["custom_domain"]),
        ("github.pages.enforce_https", live["pages"]["https_enforced"], pages["enforce_https"]),
        ("aws.account_id", live["aws_identity"]["Account"], aws["account_id"]),
        ("aws.route53.zone_name", live["zone_name"], aws["route53"]["zone_name"]),
    ]
    for resource, current, desired in checks:
        if current != desired:
            drifts.append(Drift(resource, current, desired))

    for record in aws["route53"]["records"]:
        desired = desired_record(record)
        key = (desired["name"], desired["type"])
        current = live["records"].get(key)
        if current != desired:
            drifts.append(Drift(f"aws.route53.record.{key[0]}/{key[1]}", current, desired))
    return drifts


def print_plan(drifts: list[Drift]) -> None:
    if not drifts:
        print("No drift. Live infrastructure matches infra/state.json.")
        return
    print(f"Drift detected: {len(drifts)} change(s) required.")
    for drift in drifts:
        print(f"\n~ {drift.resource}")
        print(f"  current: {json.dumps(drift.current, sort_keys=True)}")
        print(f"  desired: {json.dumps(drift.desired, sort_keys=True)}")


def apply_github(state: dict[str, Any]) -> None:
    github = state["github"]
    features = github["features"]
    repository = github["repository"]
    edit = [
        "gh",
        "repo",
        "edit",
        repository,
        "--visibility",
        github["visibility"],
        "--accept-visibility-change-consequences",
        "--homepage",
        github["homepage"],
        f"--enable-issues={str(features['issues']).lower()}",
        f"--enable-discussions={str(features['discussions']).lower()}",
        f"--enable-projects={str(features['projects']).lower()}",
        f"--enable-wiki={str(features['wiki']).lower()}",
    ]
    run(edit)

    pages = github["pages"]
    run(
        [
            "gh",
            "api",
            "--method",
            "PUT",
            f"repos/{repository}/pages",
            "-f",
            f"source[branch]={pages['branch']}",
            "-f",
            f"source[path]={pages['path']}",
            "-f",
            f"cname={pages['custom_domain']}",
            "-F",
            f"https_enforced={str(pages['enforce_https']).lower()}",
        ]
    )


def apply_dns(state: dict[str, Any]) -> None:
    route53 = state["aws"]["route53"]
    changes = []
    for record in route53["records"]:
        changes.append(
            {
                "Action": "UPSERT",
                "ResourceRecordSet": {
                    "Name": record["name"],
                    "Type": record["type"],
                    "TTL": record["ttl"],
                    "ResourceRecords": [{"Value": value} for value in record["values"]],
                },
            }
        )
    run(
        [
            "aws",
            "route53",
            "change-resource-record-sets",
            "--hosted-zone-id",
            route53["hosted_zone_id"],
            "--change-batch",
            json.dumps({"Comment": "Reconcile considerable/play-nice desired state", "Changes": changes}),
        ]
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("plan", "apply"))
    parser.add_argument("--state", type=Path, default=DEFAULT_STATE)
    parser.add_argument("--yes", action="store_true", help="required acknowledgement for apply")
    args = parser.parse_args()

    try:
        require_tools()
        state = load_state(args.state)
        live = collect(state)
        drifts = compare(state, live)
        print_plan(drifts)
        if live["aws_identity"]["Arn"].endswith(":root"):
            print(
                "warning: AWS root credentials are active; plan is read-only and apply will refuse them.",
                file=sys.stderr,
            )

        if args.command == "plan":
            return 2 if drifts else 0
        if not args.yes:
            raise ReconcileError("apply requires --yes after explicit owner authorization")
        if live["github_login"] != state["github"]["sole_publisher"]:
            raise ReconcileError("authenticated GitHub user is not the declared sole publisher")
        if live["aws_identity"]["Account"] != state["aws"]["account_id"]:
            raise ReconcileError("authenticated AWS account does not match desired state")
        if live["aws_identity"]["Arn"].endswith(":root"):
            raise ReconcileError("refusing apply with AWS root credentials; assume a least-privilege role")
        if not drifts:
            return 0

        apply_github(state)
        apply_dns(state)
        final_drifts = compare(state, collect(state))
        print("\nPost-apply verification:")
        print_plan(final_drifts)
        return 2 if final_drifts else 0
    except ReconcileError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
