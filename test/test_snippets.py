import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from pandoc_include.main import read_file


class SnippetTests(unittest.TestCase):
    def extract(self, text, **options):
        with TemporaryDirectory() as directory:
            chapter = Path(directory) / "chapter.md"
            chapter.write_text(text, encoding="utf-8")
            return read_file(chapter, options)

    def test_missing_start_matches_omitted_start(self):
        text = "Chapter one\nEND\nAppendix"
        self.assertEqual(self.extract(text, snippetEnd="END"), "Chapter one")
        self.assertEqual(
            self.extract(text, snippetStart="BEGIN", snippetEnd="END"),
            "Chapter one",
        )

    def test_missing_both_markers_in_short_file(self):
        self.assertEqual(self.extract("abc", snippetStart="BEGIN", snippetEnd="END"), "abc")

    def test_end_marker_at_start_of_file(self):
        text = "END\nAppendix"
        self.assertEqual(self.extract(text, snippetStart="BEGIN", snippetEnd="END"), "")
        self.assertEqual(self.extract(text, snippetEnd="END"), "")

    def test_multiple_snippets(self):
        text = "BEGIN\nFirst\nEND\nSkipped\nBEGIN\nSecond\nEND"
        self.assertEqual(
            self.extract(text, snippetStart="BEGIN", snippetEnd="END"),
            "First\nSecond",
        )
