# Emoji Song Guessing Game

A simple command-line quiz for testing how well you can identify popular Hindi songs from emoji clues, short meanings, and optional hints.

## Overview

The game presents a randomized selection of songs and shows:

- Emoji clues for the song
- A short clue or meaning
- A hint that can be revealed on request

Enter a song title to earn points. Type `hint` for another clue or `exit` to finish the game.

## Features

- 99 songs across romantic, dance, emotional, classic, and recent categories
- Randomized song order
- Optional hints
- Running score
- Case-insensitive answer matching
- No external Python packages required

## Requirements

- Python 3.8 or later

## Getting Started

Clone or download this repository, open a terminal in the project folder, and run:

```bash
python main.py
```

### Example

```text
Guess the song!
Emojis: 🌙 ⏳
Meaning: lambi raaton ki
Your Guess: hint
Hint: Shershaah
```

When prompted:

- Enter the song title to answer
- Enter `hint` to reveal the hint
- Enter `exit` to end the game and display the final score

## Project Structure

```text
.
├── main.py           # Game loop, input, hints, and score
├── song_data.py      # Song titles, emojis, meanings, and hints
├── tests/
│   └── test_song_data.py
├── README.md
└── LICENSE
```

## Customize the Song Data

Songs are stored in `Songs_dict` in `song_data.py`. Add or edit an entry using the song title as the key:

```python
"Example Song": {
    "emojis": "🌧️ 🎶",
    "meanings": "Rain and music bring old memories closer",
    "hint": "A romantic film released in 2010"
}
```

Keep each entry concise and avoid repeating the song title in the meaning or hint.

## Testing

Run all tests from the project directory:

```bash
python -m unittest discover -s tests
```

The tests verify that songs contain non-empty clue fields and that the dataset contains 99 songs.

## License

This project is licensed under the [MIT License](LICENSE).

Song titles, artist names, film names, and other third-party names belong to their respective owners. Use and redistribution of the project code does not grant any rights to associated trademarks or copyrighted media.
