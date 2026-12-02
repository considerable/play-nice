import json
import tempfile
import unittest
from pathlib import Path

import reconcile


class ReconcileTests(unittest.TestCase):
    def test_normalize_record_sorts_values(self):
        record = {
            "Name": "Play-Nice.org.",
            "Type": "A",
            "TTL": 300,
            "ResourceRecords": [{"Value": "2.2.2.2"}, {"Value": "1.1.1.1"}],
        }
        self.assertEqual(
            reconcile.normalize_record(record),
            {
                "name": "play-nice.org.",
                "type": "A",
                "ttl": 300,
                "values": ["1.1.1.1", "2.2.2.2"],
            },
        )

    def test_duplicate_record_keys_are_rejected(self):
        state = json.loads(reconcile.DEFAULT_STATE.read_text())
        state["aws"]["route53"]["records"].append(
            state["aws"]["route53"]["records"][0]
        )
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            path.write_text(json.dumps(state))
            with self.assertRaises(reconcile.ReconcileError):
                reconcile.load_state(path)


if __name__ == "__main__":
    unittest.main()
