# Python Piano

A small piano built with Python and pygame. Every note is a sine wave generated
from one formula, and pygame draws the keyboard and plays the sounds.

## Setup

```
pip install -r requirements.txt
```

## Run

```
python piano_app.py     # piano window (uses piano.py for the sounds)
python piano_play.py    # self-contained version, keyboard + mouse
python piano.py         # plays a C major scale
```

## Keys

- White keys: `A S D F G H J K`
- Black keys: `W E T Z U`

## How it works

`piano.py` turns each note's frequency into a sine wave:
`np.sin(2 * np.pi * freq * t)`. `piano_app.py` draws the keys and plays the
matching sound when you press a key.
