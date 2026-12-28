import importlib.util
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "find-orphans.py"
SPEC = importlib.util.spec_from_file_location("find_orphans", SCRIPT)
find_orphans_module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(find_orphans_module)


class FindOrphansTests(unittest.TestCase):
    def test_resolves_vault_relative_links_with_alias_and_heading(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            vault_root = Path(temp_dir) / "vault"
            wiki_root = vault_root / "raw" / "30_WIKI"
            dashboard = wiki_root / "Dashboard"
            dashboard.mkdir(parents=True)
            (vault_root / "HOME.md").write_text(
                "[[raw/30_WIKI/Dashboard/00_Capture#Start|Capture]]",
                encoding="utf-8",
            )
            (dashboard / "00_Capture.md").write_text("[[Index]]", encoding="utf-8")
            (wiki_root / "Index.md").write_text("Index", encoding="utf-8")
            (wiki_root / "Unlinked.md").write_text("Unlinked", encoding="utf-8")

            self.assertEqual(
                find_orphans_module.find_orphans(wiki_root, vault_root),
                ["Unlinked"],
            )

    def test_wiki_note_with_outgoing_link_is_not_an_orphan(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            vault_root = Path(temp_dir) / "vault"
            wiki_root = vault_root / "raw" / "30_WIKI"
            wiki_root.mkdir(parents=True)
            (wiki_root / "Source.md").write_text("[[Target]]", encoding="utf-8")
            (wiki_root / "Target.md").write_text("Target", encoding="utf-8")
            (wiki_root / "Unlinked.md").write_text("Unlinked", encoding="utf-8")

            self.assertEqual(
                find_orphans_module.find_orphans(wiki_root, vault_root),
                ["Unlinked"],
            )

    def test_missing_wiki_root_fails_explicitly(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            missing_root = Path(temp_dir) / "missing"
            with self.assertRaisesRegex(FileNotFoundError, "Wiki directory not found"):
                find_orphans_module.find_orphans(missing_root, Path(temp_dir))


if __name__ == "__main__":
    unittest.main()
