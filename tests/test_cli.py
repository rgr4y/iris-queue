import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CLI = Path(__file__).resolve().parents[1] / "plugin/scripts/work_queue.py"


class QueueCLITest(unittest.TestCase):
    def test_import_is_atomic_and_keeps_existing_tasks(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            database = root / "work.sqlite3"
            tasks = root / "tasks.json"
            command = [sys.executable, str(CLI), "--db", str(database)]

            def run(*arguments):
                return subprocess.run([*command, *arguments], capture_output=True, text=True)

            task = {"id": "ONE", "title": "Review docs", "scope": "docs", "source": "brief.md"}
            tasks.write_text(json.dumps([task]))
            self.assertNotEqual(run("import", str(tasks)).returncode, 0)
            self.assertFalse(database.exists())
            self.assertEqual(run("init").returncode, 0)

            tasks.write_text(json.dumps([task, {"id": "BROKEN"}]))
            self.assertNotEqual(run("import", str(tasks)).returncode, 0)
            self.assertEqual(json.loads(run("export").stdout), [])

            tasks.write_text(json.dumps([task]))
            self.assertEqual(json.loads(run("import", str(tasks)).stdout)["added"], ["ONE"])
            tasks.write_text(json.dumps([{**task, "title": "Replacement"}]))
            self.assertEqual(json.loads(run("import", str(tasks)).stdout)["existing"], ["ONE"])

            claim = json.loads(run("claim", "--agent", "worker", "--id", "ONE").stdout)
            self.assertEqual(claim["title"], task["title"])
            self.assertEqual(claim["source"], task["source"])


if __name__ == "__main__":
    unittest.main()
