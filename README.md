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
- Custom 15x15 Ludo board with center home triangles, corner player names, move previews, and animated tokens
- Clickable 3D dice roller with roll animation
- Flexible player setup with custom names and automatic color swapping
- Mid-match player renaming without resetting token positions
- Match history, token progress summary, and rules list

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
