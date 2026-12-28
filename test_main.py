import json, os, subprocess, sys, tempfile, unittest
from pathlib import Path

import main

HERE = Path(__file__).parent


class RibbonTest(unittest.TestCase):
    def test_exchange_shape(self):
        entry = main.load_entry()
        self.assertLessEqual(len(entry), main.LIMIT)
        self.assertIn("90 out of 100, it stays", entry)

    def test_payloads_are_valid_json(self):
        for name in ("ribbon.json", "ribbon-second.json"):
            payload = json.loads((HERE / name).read_text(encoding="utf-8"))
            self.assertIn("Shelf Ghost", payload["page"])

    def test_writes_entry(self):
        with tempfile.TemporaryDirectory() as d:
            env = {**os.environ, "MAKEFUN_OUTPUT_DIR": d}
            r = subprocess.run([sys.executable, "main.py"], cwd=HERE, env=env,
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual((Path(d) / "entry.txt").read_text(encoding="utf-8"),
                             main.load_entry() + "\n")


if __name__ == "__main__":
    unittest.main()
