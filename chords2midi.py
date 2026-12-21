#!/usr/bin/env python3
"""Text Chords to MIDI.

Convert textual chord progressions (e.g. C G Am F) into playable MIDI files,
from the command line or in interactive mode.

Created and maintained by Claude Mensah (Elonm), AI and cybersecurity
consultant based in Strasbourg, France. https://mensahclaude.com
"""

import argparse
import hashlib
import os
import re
import sys

import pretty_midi
from pychord import Chord

MAX_FILENAME_LENGTH = 240


def sanitize_chord_name(chord_name: str) -> str:
    """Make a chord name safe for use in a filename.

    Sharps become "sharp" and flats become "flat", but only when the "b"
    really is a flat sign (right after a note letter), so "Bm" stays "Bm"
    while "Bb" becomes "Bflat" and "Eb" becomes "Eflat".
    """
    sanitized = chord_name.replace("#", "sharp").replace("/", "_")
    sanitized = re.sub(r"(?<=[A-G])b", "flat", sanitized)
    sanitized = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", sanitized)
    sanitized = sanitized.strip(" .")
    return sanitized or "chord"


def default_filename(chord_strings: list[str]) -> str:
    """Build the default output filename from the chord progression."""
    base = "Masterpiece_" + "_".join(
        sanitize_chord_name(chord_name) for chord_name in chord_strings
    )
    if len(base) > MAX_FILENAME_LENGTH:
        digest = hashlib.sha1(base.encode()).hexdigest()[:10]
        base = f"Masterpiece_{digest}"
    return base + ".mid"


def parse_chords(chord_strings: list[str]) -> list[Chord]:
    """Parse chord names, raising ValueError naming the invalid chord."""
    chords = []
    for chord_string in chord_strings:
        try:
            chords.append(Chord(chord_string))
        except ValueError:
            raise ValueError(f"Invalid chord: {chord_string!r}") from None
    return chords


def create_notes(
    chord: Chord,
    start_time: float,
    duration: float,
    root_pitch: int = 4,
    velocity: int = 100,
) -> list[pretty_midi.Note]:
    """Create the MIDI notes for a single chord."""
    notes = []
    for note_name in chord.components_with_pitch(root_pitch=root_pitch):
        note_number = pretty_midi.note_name_to_number(note_name)
        notes.append(
            pretty_midi.Note(
                velocity=velocity,
                pitch=note_number,
                start=start_time,
                end=start_time + duration,
            )
        )
    return notes


def create_midi_file(
    chords: list[Chord],
    filename: str,
    bpm: float = 120.0,
    beats_per_chord: float = 4.0,
    instrument: str = "Acoustic Grand Piano",
    root_pitch: int = 4,
    velocity: int = 100,
) -> None:
    """Write the chord progression to a MIDI file."""
    seconds_per_chord = beats_per_chord * 60.0 / bpm
    midi_data = pretty_midi.PrettyMIDI(initial_tempo=bpm)
    program = pretty_midi.instrument_name_to_program(instrument)
    track = pretty_midi.Instrument(program=program, name=instrument)
    for index, chord in enumerate(chords):
        track.notes.extend(
            create_notes(
                chord,
                start_time=index * seconds_per_chord,
                duration=seconds_per_chord,
                root_pitch=root_pitch,
                velocity=velocity,
            )
        )
    midi_data.instruments.append(track)
    midi_data.write(filename)


def get_chord_progression_input() -> list[str]:
    """Ask the user for a chord progression in interactive mode."""
    print("Welcome to Text Chords to MIDI!")
    print("I will help you compose your MIDI masterpiece.")
    chord_input = input(
        "Please enter your chord progression, separated by spaces "
        "(e.g., C G Am F): "
    )
    return chord_input.strip().split()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Convert textual chord progressions (e.g. C G Am F) into "
            "playable MIDI files. Without arguments, runs interactively."
        )
    )
    parser.add_argument(
        "chords",
        nargs="*",
        help="Chord progression, e.g. C G Am F (interactive if omitted)",
    )
    parser.add_argument(
        "-o", "--output", help="Output .mid file path (default: auto-named)"
    )
    parser.add_argument(
        "--bpm", type=float, default=120.0, help="Tempo in BPM (default: 120)"
    )
    parser.add_argument(
        "--beats",
        type=float,
        default=4.0,
        help="Duration of each chord in beats (default: 4)",
    )
    parser.add_argument(
        "--instrument",
        default="Acoustic Grand Piano",
        help='General MIDI instrument name (default: "Acoustic Grand Piano")',
    )
    parser.add_argument(
        "--octave",
        type=int,
        default=4,
        help="Reference octave for chord roots (default: 4)",
    )
    parser.add_argument(
        "--velocity",
        type=int,
        default=100,
        help="Note velocity, 1-127 (default: 100)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.bpm <= 0:
        print("Error: --bpm must be greater than 0.", file=sys.stderr)
        return 2
    if args.beats <= 0:
        print("Error: --beats must be greater than 0.", file=sys.stderr)
        return 2
    if not 1 <= args.velocity <= 127:
        print("Error: --velocity must be between 1 and 127.", file=sys.stderr)
        return 2
    try:
        pretty_midi.instrument_name_to_program(args.instrument)
    except (KeyError, ValueError):
        print(f"Error: unknown instrument: {args.instrument!r}", file=sys.stderr)
        return 2

    chord_strings = args.chords or get_chord_progression_input()
    if not chord_strings:
        print("Error: no chords provided.", file=sys.stderr)
        return 2

    try:
        progression = parse_chords(chord_strings)
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2

    filename = args.output or default_filename(chord_strings)
    print("Composing your MIDI file...")
    create_midi_file(
        progression,
        filename,
        bpm=args.bpm,
        beats_per_chord=args.beats,
        instrument=args.instrument,
        root_pitch=args.octave,
        velocity=args.velocity,
    )

    if os.path.isfile(filename):
        print(f"Bravo! Your MIDI composition '{filename}' is ready.")
        return 0
    print("Something went wrong: the MIDI file was not created.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
