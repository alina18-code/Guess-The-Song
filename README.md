# 🎵 Emoji Song Guessing Game

Guess popular Hindi songs from emoji clues. Each round gives you a rebus, a short
non-spoiler meaning, and an optional hint if you get stuck.

## Features

- 99 songs across romantic, dance, emotional, classic, and recent hits
- A randomized order each time you play
- Optional hints and a running score
- No third-party Python packages required

## Run the game

1. Install Python 3.
2. Open a terminal in this project folder.
3. Start the game:

   ```bash
   python main.py
   ```

Enter the song title to answer. Type `hint` to reveal a clue or `exit` to stop
and see your score. Song titles are matched without regard to capitalization
and with surrounding spaces ignored.

## Add or edit songs

Songs are stored in [`song_data.py`](./song_data.py). Add an entry to
`Songs_dict` using the song title as the key:

```python
"Example Song": {
    "emojis": "🌧️ 🎶",
    "meanings": "A reflective tune for a rainy evening",
    "hint": "A clue about the film or artist"
}
```

Keep the meaning broad so it helps without giving away the title. Hints should
also avoid repeating the answer. Run the data checks after editing:

```bash
python -m unittest discover -s tests
```

## Push to GitHub

Create an empty repository on GitHub, then run these commands from the project
folder (replace the URL with your repository's URL):

```bash
git init
git add main.py song_data.py README.md .gitignore tests
git commit -m "Prepare emoji song guessing game"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

The `.gitignore` excludes Python cache files and virtual environments.

## Ideas for future improvements

- Accept common alternate spellings and minor typos in song titles.
- Add a skip option, difficulty levels, and a configurable number of rounds.
- Add tests for gameplay and validate song metadata as the dataset grows.
- Confirm song titles, film associations, and emoji clues against reliable
  sources; add a license and attribution before redistributing the dataset.
