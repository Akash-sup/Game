import streamlit as st
from game.board import Board
from game.players import RandomPlayer, RulePlayer

st.set_page_config(page_title="Connect Four", page_icon="🔴")

SYMBOLS = {0: "⚪", 1: "🔴", 2: "🟡"}
AI_PLAYERS = {"Random": RandomPlayer(), "Rule-based": RulePlayer()}

if "board" not in st.session_state:
    st.session_state.board = Board()


def new_game():
    st.session_state.board = Board()


def play(col):
    board = st.session_state.board
    if board.is_game_over() or col not in board.valid_moves():
        return
    board.drop_piece(col)

    opponent = st.session_state.opponent
    if opponent != "Human" and not board.is_game_over():
        ai_col = AI_PLAYERS[opponent].choose_move(board)
        board.drop_piece(ai_col)


st.sidebar.header("Game setup")
opponent = st.sidebar.selectbox(
    "Opponent",
    ["Human", "Random", "Rule-based"],
    key="opponent",
    on_change=new_game,
)

name1 = st.sidebar.text_input("Player 1 (red)", value="Player 1", key="name1", max_chars=20).strip() or "Player 1"
if opponent == "Human":
    name2 = st.sidebar.text_input("Player 2 (yellow)", value="Player 2", key="name2", max_chars=20).strip() or "Player 2"
else:
    name2 = f"Computer ({opponent})"

NAMES = {1: f"{name1} (red)", 2: f"{name2} (yellow)"}

board = st.session_state.board
winner = board.check_winner()

st.title("Connect Four")

if winner:
    st.success(f"{NAMES[winner]} wins!")
elif board.is_draw():
    st.info("It's a draw.")
else:
    st.write(f"Turn: **{NAMES[board.current_player]}**")

valid = board.valid_moves()
game_over = board.is_game_over()

cols = st.columns(7)
for c in range(7):
    cols[c].button(
        str(c + 1),
        key=f"col_{c}",
        on_click=play,
        args=(c,),
        disabled=game_over or c not in valid,
        use_container_width=True,
    )

rows = ["".join(SYMBOLS[cell] for cell in row) for row in board.board]
st.markdown(
    "<div style='font-size:34px; line-height:1.35; text-align:center'>"
    + "<br>".join(rows)
    + "</div>",
    unsafe_allow_html=True,
)

st.button("New Game", on_click=new_game)