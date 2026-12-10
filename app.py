import os
import random

import streamlit as st

from game.board import Board
from game.minimax import MinimaxPlayer
from game.players import RandomPlayer, RulePlayer

MODEL_PATH = "models/ppo_connect4.zip"

COLORS = {
    "Red": "#e53935",
    "Yellow": "#fdd835",
    "Green": "#43a047",
    "Orange": "#fb8c00",
    "Purple": "#8e24aa",
    "Pink": "#ec407a",
    "Cyan": "#00acc1",
    "Brown": "#795548",
}

st.set_page_config(page_title="Connect Four AI", page_icon="🔴")

st.html(
    """
<style>
.st-key-buttons [data-testid="stHorizontalBlock"],
.st-key-board [data-testid="stHorizontalBlock"] {
    flex-wrap: nowrap !important;
    gap: 6px !important;
    padding: 0 10px;
}
.st-key-buttons [data-testid="stColumn"],
.st-key-board [data-testid="stColumn"] {
    min-width: 0 !important;
    width: auto !important;
    flex: 1 1 0 !important;
}
.st-key-board [data-testid="stHorizontalBlock"] {
    background: #1e4fbf;
    border-radius: 14px;
    padding-top: 10px;
    padding-bottom: 10px;
    box-shadow: 0 6px 16px rgba(0, 0, 0, 0.25);
}
.st-key-buttons button {
    padding: 0;
    min-height: 34px;
}
.c4col {
    display: flex;
    flex-direction: column;
    gap: 6px;
    overflow: hidden;
    border-radius: 8px;
}
.c4cell {
    width: 100%;
    aspect-ratio: 1 / 1;
    border-radius: 50%;
    background: #f1f5f9;
    box-shadow: inset 0 3px 6px rgba(0, 0, 0, 0.35);
    position: relative;
}
.c4disc {
    position: absolute;
    inset: 0;
    border-radius: 50%;
    box-shadow: inset 0 -4px 0 rgba(0, 0, 0, 0.2), inset 0 3px 4px rgba(255, 255, 255, 0.35);
}
.c4drop {
    z-index: 2;
    animation: c4fall 0.5s cubic-bezier(0.45, 0, 0.9, 0.6) both;
}
@keyframes c4fall {
    0% { transform: translateY(calc(var(--fall) * -112%)); }
    78% { transform: translateY(0); }
    88% { transform: translateY(-10%); }
    100% { transform: translateY(0); }
}
</style>
"""
)


@st.cache_resource
def load_ai_players():
    players = {
        "Random": RandomPlayer(),
        "Rule-based": RulePlayer(),
        "Minimax (Easy)": MinimaxPlayer(depth=2),
        "Minimax (Medium)": MinimaxPlayer(depth=4),
        "Minimax (Hard)": MinimaxPlayer(depth=6),
    }
    if os.path.exists(MODEL_PATH):
        from agents.ppo_player import PPOPlayer
        players["RL Agent (PPO)"] = PPOPlayer(MODEL_PATH)
    return players


AI_PLAYERS = load_ai_players()


def pick_ai_color(exclude):
    return random.choice([name for name in COLORS if name != exclude])


def landing_row(board, col):
    for row in range(Board.ROWS - 1, -1, -1):
        if board.board[row][col] == 0:
            return row
    return None


def new_game():
    st.session_state.board = Board()
    st.session_state.drops = []
    st.session_state.ai_color = pick_ai_color(st.session_state.get("color1", "Red"))


def color_changed():
    if st.session_state.opponent != "Human" and st.session_state.ai_color == st.session_state.color1:
        st.session_state.ai_color = pick_ai_color(st.session_state.color1)


if "board" not in st.session_state:
    new_game()


def drop(board, col, delay):
    row = landing_row(board, col)
    board.drop_piece(col)
    st.session_state.drops.append((row, col, delay))


def play(col):
    board = st.session_state.board
    if board.is_game_over() or col not in board.valid_moves():
        return
    st.session_state.drops = []
    drop(board, col, 0.0)

    opponent = st.session_state.opponent
    if opponent != "Human" and not board.is_game_over():
        ai_col = AI_PLAYERS[opponent].choose_move(board)
        drop(board, ai_col, 0.55)


st.sidebar.header("Game setup")
opponent = st.sidebar.selectbox(
    "Opponent",
    ["Human"] + list(AI_PLAYERS.keys()),
    key="opponent",
    on_change=new_game,
)

name1 = st.sidebar.text_input("Player 1 name", value="Player 1", key="name1", max_chars=20).strip() or "Player 1"
color1 = st.sidebar.selectbox("Player 1 colour", list(COLORS.keys()), index=0, key="color1", on_change=color_changed)

if opponent == "Human":
    name2 = st.sidebar.text_input("Player 2 name", value="Player 2", key="name2", max_chars=20).strip() or "Player 2"
    other = [c for c in COLORS if c != color1]
    if st.session_state.get("color2") not in other:
        st.session_state.color2 = "Yellow" if "Yellow" in other else other[0]
    color2 = st.sidebar.selectbox("Player 2 colour", other, key="color2")
else:
    name2 = f"Computer ({opponent})"
    color2 = st.session_state.ai_color
    st.sidebar.caption(f"The computer picked **{color2}** at random.")

if "RL Agent (PPO)" not in AI_PLAYERS:
    st.sidebar.caption("RL agent not found. Run python -m agents.train_ppo to train it.")

PLAYER_COLORS = {1: COLORS[color1], 2: COLORS[color2]}
NAMES = {1: f"{name1} ({color1.lower()})", 2: f"{name2} ({color2.lower()})"}

board = st.session_state.board
winner = board.check_winner()

st.title("Connect Four AI")

if winner:
    st.success(f"{NAMES[winner]} wins!")
elif board.is_draw():
    st.info("It's a draw.")
else:
    st.markdown(
        f"Turn: <span style='color:{PLAYER_COLORS[board.current_player]}; font-size:1.2em'>●</span> "
        f"**{NAMES[board.current_player]}**",
        unsafe_allow_html=True,
    )

valid = board.valid_moves()
game_over = board.is_game_over()
drops = {(row, col): delay for row, col, delay in st.session_state.drops}


def column_html(col):
    cells = []
    for row in range(Board.ROWS):
        value = board.board[row][col]
        disc = ""
        if value:
            if (row, col) in drops:
                disc = (
                    f"<div class='c4disc c4drop' style='background:{PLAYER_COLORS[value]};"
                    f"--fall:{row + 1}; animation-delay:{drops[(row, col)]}s'></div>"
                )
            else:
                disc = f"<div class='c4disc' style='background:{PLAYER_COLORS[value]}'></div>"
        cells.append(f"<div class='c4cell'>{disc}</div>")
    return "<div class='c4col'>" + "".join(cells) + "</div>"


with st.container(key="buttons"):
    button_cols = st.columns(Board.COLS)
    for c in range(Board.COLS):
        button_cols[c].button(
            str(c + 1),
            key=f"col_{c}",
            on_click=play,
            args=(c,),
            disabled=game_over or c not in valid,
            use_container_width=True,
        )

with st.container(key="board"):
    board_cols = st.columns(Board.COLS)
    for c in range(Board.COLS):
        board_cols[c].html(column_html(c))

st.session_state.drops = []

st.button("New Game", on_click=new_game)
