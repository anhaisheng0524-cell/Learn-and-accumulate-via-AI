import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class GenerateLearningAssetTest(unittest.TestCase):
    def test_generate_learning_asset_creates_expected_files(self):
        repo = Path(__file__).resolve().parents[1]
        note = repo / "examples" / "sample-course-note.md"
        script = repo / "scripts" / "generate_learning_asset.py"

        with tempfile.TemporaryDirectory() as tmp:
            output_dir = Path(tmp)
            result = subprocess.run(
                [sys.executable, str(script), str(note), "--output", str(output_dir)],
                check=True,
                capture_output=True,
                text=True,
            )

            self.assertIn("Generated starter assets", result.stdout)
            files = {path.name for path in output_dir.iterdir()}

            self.assertIn(
                "sample-course-note-tokens-and-context-windows-learning-card.md",
                files,
            )
            self.assertIn("sample-course-note-tokens-and-context-windows-sop.md", files)
            self.assertIn("sample-course-note-tokens-and-context-windows-review.md", files)


if __name__ == "__main__":
    unittest.main()
