# Text Chords to MIDI

A lightweight Python CLI tool to convert textual chord progressions (e.g. `C G Am F`) into playable MIDI files. Created and maintained by **Claude Mensah (Elonm)**, AI and cybersecurity consultant based in Strasbourg, France.

Originally developed as a Flask API for my website, I made it available here as a simple open-source tool for musicians, composers, producers and hobbyists who want to hear and reuse a chord progression in any DAW.

## Features

- Command-line interface and interactive mode
- Sharps, flats, minor, seventh and slash chords (e.g. `F#m7`, `Bb`, `C/G`)
- Configurable tempo (BPM), chord duration, instrument, octave and velocity
- Clear error messages naming any invalid chord
- Safe, filesystem-friendly output filenames

## Installation

Install from [PyPI](https://pypi.org/project/text-chords-to-midi/):

```bash
pip install text-chords-to-midi
```

Or run from source:

```bash
git clone https://github.com/claude-mensah/text-chords-to-midi.git
cd text-chords-to-midi
pip install -r requirements.txt
```

## Usage

Interactive mode:

```bash
python chords2midi.py
```

Command-line mode:

Installed from PyPI:

```bash
text-chords-to-midi C G Am F
text-chords-to-midi C G Am F --bpm 110 --instrument "Electric Piano 1" -o demo.mid
```

From source:

```bash
python chords2midi.py C G Am F
python chords2midi.py C G Am F --bpm 110 --instrument "Electric Piano 1" -o demo.mid
```

Options:

| Option | Description | Default |
| --- | --- | --- |
| `-o`, `--output` | Output `.mid` file path | Auto-named |
| `--bpm` | Tempo in BPM | `120` |
| `--beats` | Duration of each chord in beats | `4` |
| `--instrument` | General MIDI instrument name | `Acoustic Grand Piano` |
| `--octave` | Reference octave for chord roots | `4` |
| `--velocity` | Note velocity, 1-127 | `100` |

The example progression `C G Am F` produces [`Masterpiece_C_G_Am_F.mid`](Masterpiece_C_G_Am_F.mid), included in this repository.

## Tests

```bash
python -m unittest discover tests
```

## About the author

I am Claude Mensah, also known as Elonm, based in Strasbourg, France. I work at the intersection of artificial intelligence, cybersecurity and music: I build practical software, audit systems and networks, and compose and perform as a recording artist. This small tool sits exactly at that crossing point between code and music.

*Je suis Claude Mensah (Elonm), consultant en intelligence artificielle et cybersécurité à Strasbourg, et compositeur. Cet outil open source relie mes deux univers : le code et la musique.*

- Official website: [mensahclaude.com](https://mensahclaude.com)
- PyPI: [pypi.org/project/text-chords-to-midi](https://pypi.org/project/text-chords-to-midi/)
- Browser demo: [huggingface.co/spaces/mensahclaude/text-chords-to-midi](https://huggingface.co/spaces/mensahclaude/text-chords-to-midi)
- GhostLock, my open-source Android privacy tool: [github.com/claude-mensah/GhostLock](https://github.com/claude-mensah/GhostLock)
- GitHub: [github.com/claude-mensah](https://github.com/claude-mensah)
- LinkedIn: [linkedin.com/in/claude-mensah-a18408408](https://www.linkedin.com/in/claude-mensah-a18408408)
- YouTube: [youtube.com/@mensahclaude](https://www.youtube.com/@mensahclaude)
- Medium: [medium.com/@claude-mensah](https://medium.com/@claude-mensah)
- Substack: [claudemensah.substack.com](https://claudemensah.substack.com)
- About.me: [about.me/claude.mensah](https://about.me/claude.mensah)

## License

See the [LICENSE](LICENSE) file in this repository.
