import importlib.util
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "vault_audit.py"
SPEC = importlib.util.spec_from_file_location("vault_audit", SCRIPT)
vault_audit_module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(vault_audit_module)


class VaultAuditTests(unittest.TestCase):
    def test_report_handles_legacy_console_encodings(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            env = os.environ.copy()
            env["PYTHONIOENCODING"] = "ascii"
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "--vault", temp_dir],
                capture_output=True,
                env=env,
                check=False,
            )

        self.assertEqual(result.returncode, 0, result.stderr.decode("ascii", errors="replace"))

    def test_excludes_copilot_tool_directory_from_content_inventory(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            vault_root = Path(temp_dir)
            content_note = vault_root / "raw" / "Note.md"
            tool_note = vault_root / "copilot" / "copilot-conversations" / "Session.md"
            content_note.parent.mkdir(parents=True)
            tool_note.parent.mkdir(parents=True)
            content_note.write_text("[[copilot/copilot-conversations/Session]]", encoding="utf-8")
            tool_note.write_text("Generated session note", encoding="utf-8")

            vault = vault_audit_module.Vault(vault_root)
            links = vault.scan_links()

            self.assertIn(content_note, vault.content_notes)
            self.assertNotIn(tool_note, vault.notes)
            self.assertEqual(links["missing"], 0)
            self.assertEqual(links["out_of_scope"], 1)


if __name__ == "__main__":
    unittest.main()
