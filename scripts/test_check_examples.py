#!/usr/bin/env python3
"""Unit tests for scripts/check_examples.py."""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_examples  # noqa: E402


class CheckExamplesTest(unittest.TestCase):
    def test_full_file_and_excerpt_checks(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            docs = root / "docs" / "01-foundations"
            examples = root / "examples" / "ch06-demo"
            docs.mkdir(parents=True)
            examples.mkdir(parents=True)

            sample = "# app.py\ndef hello():\n    return 'hi'\n\ndef bye():\n    return 'bye'\n"
            (examples / "app.py").write_text(sample, encoding="utf-8")

            chapter = docs / "06-demo.md"
            chapter.write_text(
                "```python\n" + sample + "```\n\n"
                "```python\n# excerpt: app.py\ndef bye():\n    return 'bye'\n```\n",
                encoding="utf-8",
            )
            checked, errors = check_examples.check_chapter(chapter, root / "examples")
            self.assertEqual(checked, 2)
            self.assertEqual(errors, [])

    def test_bad_excerpt_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            docs = root / "docs" / "01-foundations"
            examples = root / "examples" / "ch06-demo"
            docs.mkdir(parents=True)
            examples.mkdir(parents=True)

            (examples / "app.py").write_text("# app.py\ndef real():\n    pass\n", encoding="utf-8")
            chapter = docs / "06-demo.md"
            chapter.write_text("```python\n# excerpt: app.py\ndef fake():\n    pass\n```\n", encoding="utf-8")

            checked, errors = check_examples.check_chapter(chapter, root / "examples")
            self.assertEqual(checked, 1)
            self.assertEqual(len(errors), 1)
            self.assertIn("excerpt for app.py not found", errors[0])


if __name__ == "__main__":
    unittest.main()
