import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "vault_audit.py"
SPEC = importlib.util.spec_from_file_location("vault_audit", SCRIPT)
vault_audit_module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(vault_audit_module)


class VaultAuditTests(unittest.TestCase):
    def test_git_audit_commands_disable_external_fsmonitor(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            vault = vault_audit_module.Vault(Path(temp_dir))
            with mock.patch.object(vault_audit_module.shutil, "which", return_value="git"), \
                    mock.patch.object(vault_audit_module.subprocess, "run",
                                      return_value=mock.Mock(stdout="")) as run:
                vault.config_hygiene()

        commands = [call.args[0] for call in run.call_args_list]
        self.assertEqual(len(commands), 2)
        for command in commands:
            self.assertEqual(command[1:3], ["-c", "core.fsmonitor=false"])

    def test_json_and_report_writes_markdown_without_contaminating_json_stdout(self):
        with tempfile.TemporaryDirectory(dir=SCRIPT.parents[2]) as temp_dir:
            report_path = Path(temp_dir) / "audit.md"
            result = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT),
                    "--vault",
                    temp_dir,
                    "--json",
                    "--report",
                    str(report_path),
                ],
                capture_output=True,
                text=True,
                check=False,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIsInstance(json.loads(result.stdout), dict)
            self.assertIn("# Vault audit", report_path.read_text(encoding="utf-8"))
            self.assertIn("report written to", result.stderr)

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

    def test_skips_links_from_noise_and_archive_sources_by_default(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            vault_root = Path(temp_dir)
            for sub in ("10_Templates", "20_Prompts", "99_Meta/skills", "04_Archive", "99_Meta/archive"):
                folder = vault_root / "raw" / sub
                folder.mkdir(parents=True, exist_ok=True)
                (folder / "Noise.md").write_text("[[Missing Noise]]", encoding="utf-8")
            (vault_root / "raw" / "Content.md").write_text("[[Missing Content]]", encoding="utf-8")

            links = vault_audit_module.Vault(vault_root).scan_links()
            self.assertEqual(links["noise_notes_skipped"], 5)
            self.assertEqual(links["missing"], 1)
            self.assertIn("missing content", links["missing_by_target"])
            self.assertNotIn("missing noise", links["missing_by_target"])

            full_links = vault_audit_module.Vault(vault_root, include_noise_links=True).scan_links()
            self.assertEqual(full_links["noise_notes_skipped"], 0)
            self.assertEqual(full_links["missing"], 6)


if __name__ == "__main__":
    unittest.main()
