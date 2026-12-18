"""Tests for the fridge-at-midnight one-liner entry."""

import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import main


class LineShapeTests(unittest.TestCase):
    def test_within_character_cap(self):
        self.assertGreaterEqual(len(main.LINE), 1)
        self.assertLessEqual(len(main.LINE), 280)

    def test_single_line_and_sentence(self):
        self.assertNotIn("\n", main.LINE)
        self.assertTrue(main.LINE.endswith("."))
        # One sentence: the only full stop is the final one.
        self.assertEqual(main.LINE.count("."), 1)

    def test_not_whitespace_only(self):
        self.assertTrue(main.LINE.strip())

    def test_scene_is_the_midnight_fridge(self):
        lowered = main.LINE.lower()
        self.assertIn("fridge", lowered)
        self.assertIn("midnight", lowered)

    def test_avoids_stock_fridge_moves(self):
        lowered = main.LINE.lower()
        for stock in ("diet", "snack raid", "sad light", "glow"):
            self.assertNotIn(stock, lowered)

    def test_utf8_encodable(self):
        self.assertEqual(main.LINE.encode("utf-8").decode("utf-8"), main.LINE)


class ValidationTests(unittest.TestCase):
    def test_rejects_blank(self):
        with self.assertRaises(ValueError):
            main.check_line("   ")

    def test_rejects_over_cap(self):
        with self.assertRaises(ValueError):
            main.check_line("x" * 281)

    def test_rejects_newline(self):
        with self.assertRaises(ValueError):
            main.check_line("fridge\nmidnight")


class WriteTests(unittest.TestCase):
    def test_main_writes_exact_line_to_output_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "nested" / "entry.txt"
            with mock.patch.dict(os.environ, {"OUTPUT_PATH": str(target)}):
                main.main()
            self.assertEqual(target.read_text(encoding="utf-8"), main.LINE)

    def test_default_output_is_grader_path(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            self.assertEqual(main.output_path(), Path("/output/entry.txt"))


if __name__ == "__main__":
    unittest.main()
