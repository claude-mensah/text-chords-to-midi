"""Unit tests for chords2midi."""

import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from chords2midi import (  # noqa: E402
    create_midi_file,
    default_filename,
    main,
    parse_chords,
    sanitize_chord_name,
)


class TestSanitizeChordName(unittest.TestCase):
    def test_minor_chord_keeps_its_b(self):
        self.assertEqual(sanitize_chord_name("Bm"), "Bm")

    def test_flat_becomes_flat(self):
        self.assertEqual(sanitize_chord_name("Bb"), "Bflat")
        self.assertEqual(sanitize_chord_name("Eb"), "Eflat")
        self.assertEqual(sanitize_chord_name("Bbm7"), "Bflatm7")

    def test_sharp_and_slash(self):
        self.assertEqual(sanitize_chord_name("F#m7"), "Fsharpm7")
        self.assertEqual(sanitize_chord_name("C/G"), "C_G")

    def test_forbidden_characters_removed(self):
        self.assertNotIn("/", sanitize_chord_name("C/G"))
        self.assertNotIn("\\", sanitize_chord_name("C\\G"))


class TestParseChords(unittest.TestCase):
    def test_valid_progression(self):
        self.assertEqual(len(parse_chords(["C", "G", "Am", "F"])), 4)

    def test_invalid_chord_is_named(self):
        with self.assertRaises(ValueError) as context:
            parse_chords(["C", "NotAChord"])
        self.assertIn("NotAChord", str(context.exception))


class TestDefaultFilename(unittest.TestCase):
    def test_classic_progression(self):
        self.assertEqual(
            default_filename(["C", "G", "Am", "F"]), "Masterpiece_C_G_Am_F.mid"
        )

    def test_long_progression_is_hashed(self):
        filename = default_filename(["Cmaj7"] * 100)
        self.assertLessEqual(len(filename), 255)
        self.assertTrue(filename.endswith(".mid"))


class TestCreateMidiFile(unittest.TestCase):
    def test_generates_non_empty_midi(self):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "test.mid")
            create_midi_file(parse_chords(["C", "G", "Am", "F"]), path)
            self.assertTrue(os.path.isfile(path))
            self.assertGreater(os.path.getsize(path), 0)

    def test_main_cli(self):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "cli.mid")
            self.assertEqual(main(["C", "G", "Am", "F", "-o", path]), 0)
            self.assertTrue(os.path.isfile(path))

    def test_main_rejects_invalid_chord(self):
        self.assertEqual(main(["NotAChord"]), 2)


if __name__ == "__main__":
    unittest.main()
