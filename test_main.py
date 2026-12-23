import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import main


class EntryTests(unittest.TestCase):
    def test_exact_entry_and_length(self):
        self.assertEqual(
            main.ENTRY,
            "I stopped between 8 and 9 because Mr. Alvarez on 9 sends me "
            "down empty twice a day for his newspaper, and I'm an "
            "elevator, not his golden retriever.",
        )
        self.assertEqual(len(main.ENTRY), 148)
        self.assertLessEqual(len(main.ENTRY), 160)

    def test_entry_is_one_clean_first_person_line(self):
        self.assertEqual(main.validate_entry(main.ENTRY), main.ENTRY)
        self.assertNotIn("\n", main.ENTRY)
        self.assertNotIn("\r", main.ENTRY)
        self.assertFalse(main.ENTRY.startswith(('"', "'", "“", "‘")))
        self.assertTrue(main.ENTRY.startswith("I stopped between 8 and 9"))

    def test_rejects_overlong_blank_multiline_and_quoted(self):
        bad_entries = [
            "I " + "x" * 159,
            "",
            "   ",
            "I stopped.\nSorry.",
            "I stopped.\rSorry.",
            '"I stopped between floors."',
            "“I stopped between floors.”",
            " I stopped between floors.",
            "The elevator stopped between floors.",
        ]
        for bad in bad_entries:
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    main.validate_entry(bad)

    def test_write_and_readback_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "nested", "entry.txt")
            self.assertEqual(main.write_entry(path), main.ENTRY)
            with open(path, "rb") as handle:
                raw = handle.read()
            self.assertEqual(raw, main.ENTRY.encode("utf-8"))
            self.assertFalse(raw.endswith(b"\n"))


if __name__ == "__main__":
    unittest.main()
