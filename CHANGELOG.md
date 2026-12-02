# Changelog

All notable changes to the public Play Nice registry are recorded here.

## 2026-12-02

### Public registry origin

- Established [`considerable/play-nice`](https://github.com/considerable/play-nice) as the public, owner-maintained source repository.
- Established [`docs/stefanie-costi-rules.md`](https://github.com/considerable/play-nice/blob/main/docs/stefanie-costi-rules.md) as the canonical human- and agent-readable rules file.
- Configured GitHub Pages and Route 53 for `play-nice.org`.
- Enabled GitHub Pages HTTPS enforcement after certificate issuance; HTTP traffic redirects to the canonical HTTPS site as edge caches refresh.
- Renamed `registry/` to `docs/`, renamed `website/` to `app/`, and made `docs/` the GitHub Pages publishing source.
- Added a visual Pages landing page and explicit Mermaid initialization so architecture and publication-flow diagrams render in browsers.
- Designated [`https://play-nice.org/stefanie-costi-rules.md`](https://play-nice.org/stefanie-costi-rules.md) as the stable download URL for the Markdown registry. HTTPS is canonical; requests made over HTTP should redirect to HTTPS after GitHub finishes provisioning the domain certificate.
- Kept [`https://play-nice.org/`](https://play-nice.org/) as the human-facing landing page. The GitHub source file remains authoritative if the rendered site or download endpoint differs from the repository.
