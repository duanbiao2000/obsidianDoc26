import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "gen_vault_tree.py"


class GenerateVaultTreeTests(unittest.TestCase):
    def test_stdout_does_not_create_output_directory(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            vault_root = Path(temp_dir) / "vault"
            out_dir = vault_root / "reports"
            vault_root.mkdir()

            result = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT),
                    "--vault",
                    str(vault_root),
                    "--out-dir",
                    str(out_dir),
                    "--stdout",
                    "--no-full",
                    "--no-trash",
                ],
                capture_output=True,
                text=True,
                check=False,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("# 仓库目录：结构报告", result.stdout)
            self.assertFalse(out_dir.exists())


if __name__ == "__main__":
    unittest.main()
