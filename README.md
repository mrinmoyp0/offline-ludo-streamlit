# Offline Ludo

A local multiplayer Ludo game built with Streamlit.

The gameplay rules live in Python, while the board itself is rendered by a custom HTML/CSS/JS Streamlit component. It supports offline play for 2, 3, or 4 people on the same device.

## Run it

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Features

- Offline local play for 2, 3, or 4 players on the same device
- Interactive 15x15 Ludo board with classic 4-triangle center home finish, corner player nameplates, destination hover previews, and step-by-step token hopping animations
- Clickable 3D dice tray with multi-axis tumble and landing animations
- Conflict-free player color selection (automatic color swapping across Red, Green, Yellow, and Blue corners)
- Live player renaming mid-match without losing board state
- Match history, token progress summary, and built-in rules reference

## Rules Implemented

- A token needs a 6 to leave the yard
- Exact rolls are required to reach home
- Safe start and star squares cannot be used for captures
- Captures send opponents back to their yard
- Rolling a 6, capturing a token, or reaching home grants another roll
- Three consecutive sixes forfeit the turn

## Tests

```bash
python -m unittest discover -s . -p "test_*.py" -v
```
