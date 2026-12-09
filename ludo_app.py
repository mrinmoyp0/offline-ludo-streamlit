from __future__ import annotations

from html import escape

import streamlit as st

from dice_cube_component import render_dice_cube
from ludo_board_component import render_ludo_board
from ludo_engine import ALL_COLORS, COLORS_BY_COUNT, COLOR_LABELS, FINISH_PROGRESS, LudoGame


CORNER_LABELS: dict[str, str] = {
    "red": "Top-Left",
    "green": "Top-Right",
    "yellow": "Bottom-Right",
    "blue": "Bottom-Left",
}

COLOR_DOT_EMOJI: dict[str, str] = {
    "red": "🔴",
    "green": "🟢",
    "yellow": "🟡",
    "blue": "🔵",
}

OPPOSITE_COLOR: dict[str, str] = {
    "red": "yellow",
    "yellow": "red",
    "green": "blue",
    "blue": "green",
}

PAGE_CSS = """
<style>
    :root {
        --ink: #2c2015;
        --muted: rgba(58, 42, 26, 0.72);
        --line: rgba(84, 58, 32, 0.14);
        --shadow: rgba(48, 28, 12, 0.1);
        --card-top: rgba(255, 253, 249, 0.98);
        --card-bottom: rgba(246, 236, 219, 0.95);
        --red: #de3535;
        --green: #169750;
        --yellow: #d99d08;
        --blue: #255fd1;
    }

    .stApp {
        background:
            radial-gradient(circle at 12% 10%, rgba(222, 126, 68, 0.09), transparent 38%),
            radial-gradient(circle at 88% 90%, rgba(36, 148, 92, 0.08), transparent 38%),
            #f4ecde;
        color: var(--ink);
        font-family: "Segoe UI", "Trebuchet MS", system-ui, sans-serif;
    }

    iframe {
        background: transparent !important;
    }

    header[data-testid="stHeader"],
    div[data-testid="stToolbar"],
    div[data-testid="stDecoration"],
    div[data-testid="stStatusWidget"],
    #MainMenu,
    footer {
        display: none;
    }

    [data-testid="stMainBlockContainer"],
    .block-container {
        max-width: 1360px;
        padding-top: 0.55rem;
        padding-bottom: 0.75rem;
        padding-left: 1.4rem;
        padding-right: 1.4rem;
    }

    [data-testid="stHorizontalBlock"] {
        align-items: start;
    }

    [data-testid="stVerticalBlock"] {
        gap: 0.45rem;
    }

    /* Styled native bordered containers for Setup cards */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 16px !important;
        border: 1px solid var(--line) !important;
        background: linear-gradient(160deg, var(--card-top), var(--card-bottom)) !important;
        box-shadow: 0 8px 20px var(--shadow) !important;
    }

    .left-panel-anchor,
    .right-panel-anchor {
        display: none;
    }

    @media (min-width: 980px) {
        div[data-testid="stColumn"]:has(.left-panel-anchor) {
            position: sticky;
            top: 0.7rem;
            align-self: start;
        }
    }

    /* Ensure high-contrast form widgets regardless of browser theme */
    div[data-testid="stTextInput"] label p,
    div[data-testid="stSelectbox"] label p,
    div[data-testid="stSegmentedControl"] label p,
    .stMarkdown p {
        color: var(--ink);
    }

    div[data-testid="stTextInput"] label p,
    div[data-testid="stSelectbox"] label p {
        font-size: 0.78rem;
        font-weight: 600;
        color: #4a3522;
    }

    div[data-testid="stTextInput"] input {
        background: #fffdf9 !important;
        color: var(--ink) !important;
        border: 1.5px solid rgba(94, 65, 36, 0.22) !important;
        border-radius: 10px !important;
    }

    div[data-testid="stTextInput"] input:focus {
        border-color: #c86b2d !important;
        box-shadow: 0 0 0 2px rgba(200, 107, 45, 0.18) !important;
    }

    /* Buttons */
    div.stButton > button,
    div[data-testid="stPopover"] > button,
    div[data-testid="stFormSubmitButton"] > button {
        min-height: 2.38rem;
        border-radius: 11px;
        font-weight: 700;
        font-size: 0.86rem;
        background: linear-gradient(180deg, #fffdf8 0%, #efe0c6 100%);
        color: #3a2716;
        border: 1px solid rgba(94, 65, 36, 0.22);
        box-shadow:
            0 4px 10px rgba(72, 48, 24, 0.08),
            inset 0 1px 0 rgba(255, 255, 255, 0.8);
        transition: transform 120ms ease, box-shadow 120ms ease;
    }

    div.stButton > button:hover,
    div[data-testid="stPopover"] > button:hover,
    div[data-testid="stFormSubmitButton"] > button:hover {
        background: linear-gradient(180deg, #ffffff 0%, #f4e6ce 100%);
        border-color: rgba(146, 94, 42, 0.42);
        color: #2c1c0e;
        transform: translateY(-1px);
    }

    div.stButton > button[kind="primary"],
    div[data-testid="stFormSubmitButton"] > button[kind="primary"] {
        background: linear-gradient(180deg, #d37638 0%, #a55521 100%);
        color: #fffaf3;
        border-color: rgba(102, 49, 16, 0.45);
        box-shadow:
            0 8px 18px rgba(130, 68, 26, 0.24),
            inset 0 1px 0 rgba(255, 234, 210, 0.32);
    }

    div.stButton > button[kind="primary"]:hover,
    div[data-testid="stFormSubmitButton"] > button[kind="primary"]:hover {
        background: linear-gradient(180deg, #dc7e40 0%, #b15c25 100%);
        color: #ffffff;
    }

    div.stButton > button:disabled {
        opacity: 0.62;
        box-shadow: none;
        background: linear-gradient(180deg, #efe5d5 0%, #e4d5be 100%);
        color: rgba(60, 40, 23, 0.56);
        border-color: rgba(92, 62, 34, 0.14);
        transform: none;
    }

    /* Segmented Nav */
    div[data-testid="stSegmentedControl"] {
        background: rgba(255, 252, 246, 0.72);
        border: 1px solid var(--line);
        border-radius: 13px;
        padding: 3px;
    }

    /* Custom Cards */
    .brand-bar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 0.75rem;
        padding: 0.68rem 0.95rem;
        border-radius: 16px;
        background: linear-gradient(160deg, var(--card-top), var(--card-bottom));
        border: 1px solid var(--line);
        box-shadow: 0 8px 20px var(--shadow);
    }

    .brand-title {
        margin: 0 !important;
        padding: 0 !important;
        font-size: 1.38rem;
        font-weight: 800;
        line-height: 1.12;
        color: var(--ink);
    }

    .brand-sub {
        margin: 0.15rem 0 0;
        font-size: 0.76rem;
        color: var(--muted);
    }

    .mode-pill {
        display: inline-flex;
        align-items: center;
        padding: 0.26rem 0.65rem;
        border-radius: 999px;
        font-size: 0.72rem;
        font-weight: 700;
        background: rgba(200, 107, 45, 0.14);
        color: #8f4719;
        white-space: nowrap;
    }

    .turn-card {
        border-radius: 16px;
        padding: 0.78rem 0.95rem;
        background: linear-gradient(160deg, var(--card-top), var(--card-bottom));
        border: 1px solid var(--line);
        border-left-width: 6px;
        box-shadow: 0 8px 20px var(--shadow);
    }

    .turn-card.red { border-left-color: var(--red); }
    .turn-card.green { border-left-color: var(--green); }
    .turn-card.yellow { border-left-color: var(--yellow); }
    .turn-card.blue { border-left-color: var(--blue); }

    .turn-head {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 0.6rem;
        margin-bottom: 0.28rem;
    }

    .turn-player {
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        font-size: 1.02rem;
        font-weight: 800;
        color: var(--ink);
    }

    .phase-badge {
        padding: 0.18rem 0.56rem;
        border-radius: 999px;
        font-size: 0.7rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        background: rgba(64, 44, 24, 0.09);
        color: #4d3620;
    }

    .turn-status-line {
        font-size: 0.84rem;
        line-height: 1.32;
        color: #3e2d1d;
        margin-bottom: 0.42rem;
    }

    .turn-meta-row {
        display: flex;
        flex-wrap: wrap;
        gap: 0.4rem;
    }

    .meta-chip {
        display: inline-flex;
        align-items: center;
        gap: 0.32rem;
        padding: 0.2rem 0.54rem;
        border-radius: 8px;
        background: rgba(255, 255, 255, 0.72);
        border: 1px solid rgba(74, 52, 29, 0.12);
        font-size: 0.74rem;
        color: #46321f;
    }

    .meta-chip.warn {
        background: rgba(235, 168, 42, 0.2);
        border-color: rgba(185, 118, 12, 0.35);
        color: #7c4806;
        font-weight: 700;
    }

    .swatch {
        display: inline-block;
        width: 0.68rem;
        height: 0.68rem;
        border-radius: 999px;
        flex-shrink: 0;
    }

    .swatch.red { background: var(--red); }
    .swatch.green { background: var(--green); }
    .swatch.yellow { background: var(--yellow); }
    .swatch.blue { background: var(--blue); }

    /* Scoreboard */
    .board-card {
        border-radius: 16px;
        padding: 0.74rem 0.9rem;
        background: linear-gradient(160deg, var(--card-top), var(--card-bottom));
        border: 1px solid var(--line);
        box-shadow: 0 8px 20px var(--shadow);
    }

    .card-heading {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 0.45rem;
    }

    .card-heading strong {
        font-size: 0.76rem;
        text-transform: uppercase;
        letter-spacing: 0.09em;
        color: #5c432b;
    }

    .card-heading span {
        font-size: 0.72rem;
        color: var(--muted);
    }

    .score-list {
        display: flex;
        flex-direction: column;
        gap: 0.34rem;
    }

    .score-row {
        display: grid;
        grid-template-columns: 0.75rem minmax(0, 1.3fr) auto auto;
        align-items: center;
        gap: 0.5rem;
        padding: 0.38rem 0.58rem;
        border-radius: 11px;
        background: rgba(255, 255, 255, 0.72);
        border: 1px solid rgba(74, 52, 29, 0.09);
        font-size: 0.82rem;
    }

    .score-row.current {
        background: #ffffff;
        border-color: rgba(200, 107, 45, 0.42);
        box-shadow: 0 2px 8px rgba(176, 102, 42, 0.12);
    }

    .score-name {
        font-weight: 700;
        color: var(--ink);
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
    }

    .score-sub {
        font-size: 0.7rem;
        color: var(--muted);
        font-weight: 500;
        margin-left: 0.25rem;
    }

    .pips-row {
        display: inline-flex;
        align-items: center;
        gap: 0.22rem;
    }

    .pip-token {
        width: 11px;
        height: 11px;
        border-radius: 999px;
        border: 1.5px solid rgba(64, 44, 24, 0.28);
        background: transparent;
    }

    .pip-token.board.red { border-color: var(--red); background: rgba(222, 53, 53, 0.28); }
    .pip-token.board.green { border-color: var(--green); background: rgba(22, 151, 80, 0.28); }
    .pip-token.board.yellow { border-color: var(--yellow); background: rgba(217, 157, 8, 0.3); }
    .pip-token.board.blue { border-color: var(--blue); background: rgba(37, 95, 209, 0.28); }

    .pip-token.home.red { border-color: var(--red); background: var(--red); }
    .pip-token.home.green { border-color: var(--green); background: var(--green); }
    .pip-token.home.yellow { border-color: var(--yellow); background: var(--yellow); }
    .pip-token.home.blue { border-color: var(--blue); background: var(--blue); }

    .score-count {
        font-size: 0.74rem;
        font-weight: 700;
        color: #4f3924;
        min-width: 2.3rem;
        text-align: right;
    }

    .log-feed {
        margin-top: 0.45rem;
        padding-top: 0.42rem;
        border-top: 1px dashed rgba(74, 52, 29, 0.16);
        display: flex;
        flex-direction: column;
        gap: 0.22rem;
    }

    .log-item {
        font-size: 0.75rem;
        line-height: 1.28;
        color: #463321;
        padding: 0.2rem 0.42rem;
        border-radius: 7px;
        background: rgba(255, 255, 255, 0.54);
    }

    .log-item.latest {
        background: rgba(255, 255, 255, 0.9);
        font-weight: 600;
    }

    .setup-banner {
        padding: 0.72rem 0.9rem;
        border-radius: 14px;
        background: linear-gradient(160deg, var(--card-top), var(--card-bottom));
        border: 1px solid var(--line);
        box-shadow: 0 6px 16px var(--shadow);
    }

    .setup-banner h3 {
        margin: 0 0 0.18rem;
        font-size: 0.96rem;
        color: var(--ink);
    }

    .setup-banner p {
        margin: 0;
        font-size: 0.78rem;
        color: var(--muted);
        line-height: 1.32;
    }

    .slot-badge {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0.34rem 0.62rem;
        border-radius: 10px;
        background: rgba(255, 255, 255, 0.78);
        border: 1px solid var(--line);
        font-size: 0.78rem;
        font-weight: 700;
        color: var(--ink);
        margin-top: 0.2rem;
    }

    .slot-seat {
        font-size: 0.72rem;
        font-weight: 600;
        color: var(--muted);
    }

    .rules-list {
        margin: 0;
        padding-left: 1.15rem;
        display: flex;
        flex-direction: column;
        gap: 0.34rem;
        font-size: 0.8rem;
        line-height: 1.36;
        color: #3d2c1c;
    }
</style>
"""


def clean_html(markup: str) -> str:
    """Strip leading indentation so Markdown never turns HTML lines into code blocks."""
    return "\n".join(line.lstrip() for line in markup.splitlines()).strip()


def ensure_state() -> None:
    if "player_count" not in st.session_state:
        st.session_state.player_count = 4

    for index, color in enumerate(COLORS_BY_COUNT[4]):
        color_key = f"setup_player_color_{index}"
        name_key = f"setup_player_name_{index}"
        if color_key not in st.session_state:
            st.session_state[color_key] = color
        if name_key not in st.session_state:
            st.session_state[name_key] = f"Player {index + 1}"

    if "match_id" not in st.session_state:
        st.session_state.match_id = 1
    if "pending_view" in st.session_state:
        st.session_state.active_view = st.session_state.pop("pending_view")
    if "active_view" not in st.session_state:
        st.session_state.active_view = "Play"
    if "game" not in st.session_state:
        st.session_state.game = build_game_from_setup()
    if "last_board_event_id" not in st.session_state:
        st.session_state.last_board_event_id = None
    if "last_dice_event_id" not in st.session_state:
        st.session_state.last_dice_event_id = None
    if "roll_nonce" not in st.session_state:
        st.session_state.roll_nonce = 0


def set_player_count(new_count: int) -> None:
    """Switch player count while keeping every slot assigned to a unique color."""
    if new_count not in COLORS_BY_COUNT:
        return

    current_slots = [str(st.session_state.get(f"setup_player_color_{i}", ALL_COLORS[i])) for i in range(4)]

    # If still at the default 4-player order and switching to 2 players, pair opposite corners cleanly.
    if new_count == 2 and tuple(current_slots[:2]) == ("red", "green") and tuple(current_slots[2:]) == ("yellow", "blue"):
        desired = ["red", "yellow", "green", "blue"]
        for i, c in enumerate(desired):
            st.session_state[f"setup_player_color_{i}"] = c
    elif new_count == 2 and len(set(current_slots[:2])) == 2:
        pass
    else:
        seen: set[str] = set()
        repaired: list[str] = []
        for c in current_slots:
            if c in ALL_COLORS and c not in seen:
                seen.add(c)
                repaired.append(c)
        for c in ALL_COLORS:
            if c not in seen:
                seen.add(c)
                repaired.append(c)
        for i, c in enumerate(repaired):
            st.session_state[f"setup_player_color_{i}"] = c

    st.session_state.player_count = new_count


def assign_player_color(slot_index: int, target_color: str) -> None:
    """Assign target_color to slot_index, automatically swapping with whichever slot held it."""
    if target_color not in ALL_COLORS:
        return
    old_color = str(st.session_state.get(f"setup_player_color_{slot_index}", ALL_COLORS[slot_index]))
    if old_color == target_color:
        return

    for other_index in range(4):
        if other_index == slot_index:
            continue
        if st.session_state.get(f"setup_player_color_{other_index}") == target_color:
            st.session_state[f"setup_player_color_{other_index}"] = old_color
            break

    st.session_state[f"setup_player_color_{slot_index}"] = target_color


def setup_players() -> tuple[list[str], list[str]]:
    player_count = int(st.session_state.player_count)
    colors: list[str] = []
    names: list[str] = []
    for index in range(player_count):
        color = str(st.session_state.get(f"setup_player_color_{index}", ALL_COLORS[index])).strip().lower()
        name = str(st.session_state.get(f"setup_player_name_{index}", "")).strip()
        colors.append(color)
        names.append(name or f"Player {index + 1}")
    return colors, names


def build_game_from_setup() -> LudoGame:
    colors, names = setup_players()
    return LudoGame.new_game(
        player_count=int(st.session_state.player_count),
        player_names=names,
        player_colors=colors,
    )


def start_fresh_match() -> None:
    st.session_state.game = build_game_from_setup()
    st.session_state.match_id += 1
    st.session_state.last_board_event_id = None
    st.session_state.last_dice_event_id = None
    st.session_state.roll_nonce = 0


def trigger_dice_roll(game: LudoGame) -> None:
    success, _ = game.roll_dice()
    if success:
        st.session_state.roll_nonce += 1


def serialize_board_state(game: LudoGame) -> dict[str, object]:
    legal_by_id = {move.token_id: move for move in game.legal_moves()}
    tokens_payload: list[dict[str, object]] = []

    for player in game.players:
        for token in player.tokens:
            move = legal_by_id.get(token.id)
            to_cell = None
            to_progress = None
            would_capture = False
            finishes = False
            if move is not None:
                to_progress = move.to_progress
                to_cell = game.cell_id_for_progress(player.color, move.to_progress, token.number)
                would_capture = bool(game.would_capture(player.color, move.to_progress))
                finishes = move.finishes

            tokens_payload.append(
                {
                    "id": token.id,
                    "color": player.color,
                    "number": token.number,
                    "label": str(token.number + 1),
                    "progress": token.progress,
                    "cell_id": game.token_cell_id(player.color, token),
                    "movable": move is not None,
                    "to_cell": to_cell,
                    "to_progress": to_progress,
                    "would_capture": would_capture,
                    "finishes": finishes,
                    "last_moved": game.last_move is not None and game.last_move.token_id == token.id,
                }
            )

    last_move_payload = None
    if game.last_move is not None:
        last_move_payload = {
            "token_id": game.last_move.token_id,
            "color": game.last_move.color,
            "roll": game.last_move.roll,
            "from_progress": game.last_move.from_progress,
            "to_progress": game.last_move.to_progress,
            "captured_ids": list(game.last_move.captured_ids),
            "finished": game.last_move.finished,
        }

    return {
        "players": [
            {
                "color": player.color,
                "name": player.name,
                "finished": player.finished_count,
            }
            for player in game.players
        ],
        "active_colors": [player.color for player in game.players],
        "current_color": None if game.game_over else game.current_player.color,
        "winner_color": game.winner_color,
        "tokens": tokens_payload,
        "move_nonce": game.move_nonce,
        "last_move": last_move_payload,
    }


def serialize_dice_state(game: LudoGame) -> dict[str, object]:
    can_roll = not game.game_over and game.active_roll is None
    display_value = game.active_roll if game.active_roll is not None else game.last_roll

    if game.game_over:
        kicker = "Match Finished"
        badge = "Game Over"
        hint = "Start a new match to play again."
    elif game.active_roll is not None:
        kicker = f"{game.current_player.name} Rolled"
        badge = "Bonus 6!" if game.active_roll == 6 else "Move Token"
        hint = "Click any glowing token on the board."
    elif game.last_roll is not None and game.last_roll_player_name:
        if game.last_roll_color == game.current_player.color:
            kicker = f"{game.current_player.name}'s Bonus"
            badge = "Bonus Roll!"
        else:
            kicker = f"Last: {game.last_roll_player_name}"
            badge = "Next Turn"
        hint = f"{game.current_player.name}: tap the die or click Roll Dice."
    else:
        kicker = f"{game.current_player.name}'s Turn"
        badge = ""
        hint = "Tap the 3D die or click Roll Dice to start."

    return {
        "value": display_value,
        "roll_nonce": int(st.session_state.roll_nonce),
        "can_roll": can_roll,
        "accent_color": game.current_player.color,
        "kicker": kicker,
        "badge": badge,
        "hint": hint,
    }


def turn_hero_markup(game: LudoGame) -> str:
    player = game.current_player
    if game.game_over:
        winner = next((p for p in game.players if p.color == game.winner_color), player)
        phase_text = "Winner"
        accent_color = winner.color
        heading_name = f"{winner.name} ({COLOR_LABELS[winner.color]})"
    elif game.active_roll is not None:
        phase_text = "Move Token"
        accent_color = player.color
        heading_name = f"{player.name} ({COLOR_LABELS[player.color]})"
    else:
        phase_text = "Roll Dice"
        accent_color = player.color
        heading_name = f"{player.name} ({COLOR_LABELS[player.color]})"

    meta_chips: list[str] = []
    if game.last_roll is not None and game.last_roll_player_name:
        meta_chips.append(
            f'<span class="meta-chip">'
            f'<span class="swatch {escape(game.last_roll_color or player.color)}"></span>'
            f'Last roll: <strong>{game.last_roll}</strong> by {escape(game.last_roll_player_name)}'
            f"</span>"
        )
    else:
        meta_chips.append('<span class="meta-chip">Opening roll ready</span>')

    if not game.game_over and game.consecutive_sixes > 0:
        meta_chips.append(
            f'<span class="meta-chip warn">Sixes streak: {game.consecutive_sixes}/3</span>'
        )

    return clean_html(
        f"""
        <div class="turn-card {escape(accent_color)}">
            <div class="turn-head">
                <div class="turn-player">
                    <span class="swatch {escape(accent_color)}"></span>
                    <span>{escape(heading_name)}</span>
                </div>
                <span class="phase-badge">{escape(phase_text)}</span>
            </div>
            <div class="turn-status-line">{escape(game.status)}</div>
            <div class="turn-meta-row">{"".join(meta_chips)}</div>
        </div>
        """
    )


def scoreboard_markup(game: LudoGame) -> str:
    rows: list[str] = []
    for index, player in enumerate(game.players):
        is_current = not game.game_over and index == game.current_player_index
        is_winner = game.game_over and player.color == game.winner_color
        row_cls = "score-row current" if (is_current or is_winner) else "score-row"

        pips: list[str] = []
        for token in player.tokens:
            if token.progress == FINISH_PROGRESS:
                pips.append(f'<span class="pip-token home {escape(player.color)}" title="Home"></span>')
            elif token.progress >= 0:
                pips.append(f'<span class="pip-token board {escape(player.color)}" title="On board"></span>')
            else:
                pips.append('<span class="pip-token" title="In yard"></span>')

        badge_text = ""
        if is_winner:
            badge_text = '<span class="score-sub">Winner</span>'
        elif is_current:
            badge_text = '<span class="score-sub">Turn</span>'

        rows.append(
            f'<div class="{row_cls}">'
            f'<span class="swatch {escape(player.color)}"></span>'
            f'<div class="score-name">{escape(player.name)}{badge_text}</div>'
            f'<div class="pips-row">{"".join(pips)}</div>'
            f'<div class="score-count">{player.finished_count}/4</div>'
            f"</div>"
        )

    recent_items: list[str] = []
    if not game.history:
        recent_items.append('<div class="log-item">Roll the dice to start the match.</div>')
    else:
        recent = list(reversed(game.history[-2:]))
        for idx, line in enumerate(recent):
            cls = "log-item latest" if idx == 0 else "log-item"
            recent_items.append(f'<div class="{cls}">{escape(line)}</div>')

    return clean_html(
        f"""
        <div class="board-card">
            <div class="card-heading">
                <strong>Players &amp; Progress</strong>
                <span>Home tokens</span>
            </div>
            <div class="score-list">{"".join(rows)}</div>
            <div class="log-feed">{"".join(recent_items)}</div>
        </div>
        """
    )


@st.dialog("Rename Players")
def open_rename_dialog(game: LudoGame) -> None:
    match_id = int(st.session_state.match_id)
    st.caption("Edit player names below — your current board positions stay intact.")
    new_names: list[str] = []
    for idx, player in enumerate(game.players):
        val = st.text_input(
            f"{COLOR_DOT_EMOJI[player.color]} {COLOR_LABELS[player.color]} ({CORNER_LABELS[player.color]})",
            value=player.name,
            key=f"dialog_rename_{match_id}_{idx}",
            max_chars=24,
        )
        new_names.append(val)
    if st.button("Save Names", type="primary", use_container_width=True):
        game.rename_players(new_names)
        for idx, cleaned in enumerate(new_names):
            st.session_state[f"setup_player_name_{idx}"] = cleaned.strip() or f"Player {idx + 1}"
        st.rerun()


def render_play_view(game: LudoGame) -> None:
    st.markdown(turn_hero_markup(game), unsafe_allow_html=True)

    dice_event = render_dice_cube(
        serialize_dice_state(game),
        key="classic_ludo_dice",
        height=188,
    )
    if dice_event is not None:
        event_id = dice_event.get("event_id")
        if event_id is not None and event_id != st.session_state.last_dice_event_id:
            st.session_state.last_dice_event_id = event_id
            if dice_event.get("kind") == "roll":
                trigger_dice_roll(game)
            st.rerun()

    roll_col, rename_col, new_col = st.columns([1.35, 0.9, 0.95], gap="small")
    with roll_col:
        if st.button(
            "Roll Dice",
            type="primary",
            use_container_width=True,
            disabled=game.game_over or game.active_roll is not None,
        ):
            trigger_dice_roll(game)
            st.rerun()
    with rename_col:
        if st.button("Rename", use_container_width=True):
            open_rename_dialog(game)
    with new_col:
        if st.button("New Match", use_container_width=True):
            start_fresh_match()
            st.rerun()

    st.markdown(scoreboard_markup(game), unsafe_allow_html=True)


def render_players_setup_view(game: LudoGame) -> None:
    match_id = int(st.session_state.match_id)

    with st.container(border=True):
        st.markdown(
            clean_html(
                """
                <div class="card-heading" style="margin-bottom:0.2rem;">
                    <strong>Rename Active Players</strong>
                    <span>Keeps current match</span>
                </div>
                """
            ),
            unsafe_allow_html=True,
        )
        live_cols = st.columns(2, gap="small")
        live_inputs: list[str] = []
        for idx, player in enumerate(game.players):
            with live_cols[idx % 2]:
                live_inputs.append(
                    st.text_input(
                        f"{COLOR_DOT_EMOJI[player.color]} {COLOR_LABELS[player.color]}",
                        value=player.name,
                        key=f"live_edit_name_{match_id}_{idx}",
                        max_chars=24,
                    )
                )
        if st.button("Update Active Names", use_container_width=True):
            game.rename_players(live_inputs)
            for idx, val in enumerate(live_inputs):
                st.session_state[f"setup_player_name_{idx}"] = val.strip() or f"Player {idx + 1}"
            st.rerun()

    with st.container(border=True):
        st.markdown(
            clean_html(
                """
                <div class="card-heading" style="margin-bottom:0.55rem;">
                    <strong>New Match Setup</strong>
                    <span>Colors swap automatically</span>
                </div>
                """
            ),
            unsafe_allow_html=True,
        )

        count_cols = st.columns(3, gap="small")
        current_count = int(st.session_state.player_count)
        for idx, count_option in enumerate((2, 3, 4)):
            with count_cols[idx]:
                is_selected = count_option == current_count
                if st.button(
                    f"{count_option} Players",
                    key=f"pick_count_{count_option}",
                    type="primary" if is_selected else "secondary",
                    use_container_width=True,
                ):
                    set_player_count(count_option)
                    st.rerun()

        for slot_index in range(current_count):
            assigned_color = str(st.session_state.get(f"setup_player_color_{slot_index}", ALL_COLORS[slot_index]))
            st.markdown(
                clean_html(
                    f"""
                    <div class="slot-badge">
                        <span>Player {slot_index + 1}</span>
                        <span class="slot-seat">{COLOR_DOT_EMOJI[assigned_color]} {COLOR_LABELS[assigned_color]} · {CORNER_LABELS[assigned_color]}</span>
                    </div>
                    """
                ),
                unsafe_allow_html=True,
            )
            st.text_input(
                f"Player {slot_index + 1} name",
                key=f"setup_player_name_{slot_index}",
                label_visibility="collapsed",
                placeholder=f"Player {slot_index + 1}",
                max_chars=24,
            )
            color_cols = st.columns(4, gap="small")
            for col_idx, color in enumerate(ALL_COLORS):
                with color_cols[col_idx]:
                    is_picked = color == assigned_color
                    label = f"{COLOR_DOT_EMOJI[color]} {COLOR_LABELS[color]}"
                    if st.button(
                        label,
                        key=f"pick_color_{slot_index}_{color}",
                        type="primary" if is_picked else "secondary",
                        use_container_width=True,
                    ):
                        assign_player_color(slot_index, color)
                        st.rerun()

        if st.button(
            f"Start New {current_count}-Player Match",
            type="primary",
            use_container_width=True,
        ):
            start_fresh_match()
            st.session_state.pending_view = "Play"
            st.rerun()


def render_rules_and_log_view(game: LudoGame) -> None:
    st.markdown(
        clean_html(
            """
            <div class="board-card">
                <div class="card-heading">
                    <strong>Classic Ludo Rules</strong>
                    <span>Quick reference</span>
                </div>
                <ul class="rules-list">
                    <li><strong>Leaving the Yard:</strong> Roll a <strong>6</strong> to move a token onto your colored Start square.</li>
                    <li><strong>Bonus Rolls:</strong> Rolling a <strong>6</strong>, capturing an opponent token, or bringing a token home grants another roll.</li>
                    <li><strong>Three Sixes Rule:</strong> Rolling three <strong>6</strong>s in a row forfeits the third roll and passes the turn.</li>
                    <li><strong>Safe Squares:</strong> Colored Start squares and Star squares protect all tokens from capture.</li>
                    <li><strong>Winning:</strong> Reach your colored center home triangle with all 4 tokens using an exact roll.</li>
                </ul>
            </div>
            """
        ),
        unsafe_allow_html=True,
    )

    if not game.history:
        log_rows = '<div class="log-item">No moves played yet in this match.</div>'
    else:
        reversed_history = list(reversed(game.history))
        total = len(reversed_history)
        log_rows = "".join(
            f'<div class="log-item{" latest" if idx == 0 else ""}"><strong>#{total - idx}</strong> · {escape(line)}</div>'
            for idx, line in enumerate(reversed_history)
        )

    st.markdown(
        clean_html(
            f"""
            <div class="board-card">
                <div class="card-heading">
                    <strong>Full Match Log</strong>
                    <span>{len(game.history)} event{"s" if len(game.history) != 1 else ""}</span>
                </div>
                <div class="log-feed" style="border-top:none;margin-top:0;padding-top:0;">
                    {log_rows}
                </div>
            </div>
            """
        ),
        unsafe_allow_html=True,
    )


def run_app() -> None:
    st.set_page_config(page_title="Classic Ludo", page_icon="🎲", layout="wide")
    ensure_state()

    game: LudoGame = st.session_state.game
    st.markdown(PAGE_CSS, unsafe_allow_html=True)

    left_col, right_col = st.columns([1.15, 0.85], gap="large")

    with left_col:
        st.markdown('<div class="left-panel-anchor"></div>', unsafe_allow_html=True)
        board_event = render_ludo_board(
            serialize_board_state(game),
            key="classic_ludo_board",
            height=680,
        )

    if board_event is not None:
        event_id = board_event.get("event_id")
        if event_id is not None and event_id != st.session_state.last_board_event_id:
            st.session_state.last_board_event_id = event_id
            if board_event.get("kind") == "token" and board_event.get("token_id"):
                game.move_token(str(board_event["token_id"]))
            st.rerun()

    with right_col:
        st.markdown('<div class="right-panel-anchor"></div>', unsafe_allow_html=True)
        st.markdown(
            clean_html(
                f"""
                <div class="brand-bar">
                    <div>
                        <div class="brand-title">Classic Ludo</div>
                        <p class="brand-sub">Pass-and-play local tabletop match</p>
                    </div>
                    <span class="mode-pill">{len(game.players)} Players</span>
                </div>
                """
            ),
            unsafe_allow_html=True,
        )

        selected_view = st.segmented_control(
            "Navigation",
            options=["Play", "Players & Colors", "Rules & Log"],
            key="active_view",
            label_visibility="collapsed",
            width="stretch",
        )
        active_view = selected_view or "Play"

        if active_view == "Players & Colors":
            render_players_setup_view(game)
        elif active_view == "Rules & Log":
            render_rules_and_log_view(game)
        else:
            render_play_view(game)


__all__ = ["run_app"]
