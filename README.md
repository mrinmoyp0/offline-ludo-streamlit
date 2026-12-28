# Offline Ludo

A local pass-and-play Ludo game built with Python and Streamlit.

Game state and rules are handled in Python, while the board and 3D dice are rendered with custom HTML/CSS/JS Streamlit components. Supports 2, 3, or 4 players.

## Run it

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Features

- Local pass-and-play for 2, 3, or 4 players
- Custom 15x15 Ludo board with corner yards, center home triangles, move previews, and animated tokens
- Clickable 3D dice roller with roll animation
- Player setup with custom names and automatic color swapping
- Mid-match player renaming without resetting token positions
- Match log, token progress summary, and rules reference

## Rules

- Roll a 6 to move a token out of the yard
- Exact roll required to reach the center home triangle
- Start squares and star squares are safe from captures
- Capturing an opponent's token sends it back to the yard
- Rolling a 6, capturing a token, or reaching home gives a bonus roll
- Three consecutive sixes forfeit the turn

## Tests

```bash
python -m unittest discover -s . -p "test_*.py" -v
```
