from game.board import Board
from game.minimax import MinimaxPlayer


def test_minimax_takes_center_on_empty_board():
    assert MinimaxPlayer(depth=4).choose_move(Board()) == 3


def test_minimax_takes_win():
    b = Board()
    b.board[3:6, 6] = 1
    b.board[5, 0:3] = 2
    b.current_player = 1
    assert MinimaxPlayer(depth=4).choose_move(b) == 6


def test_minimax_blocks_opponent():
    b = Board()
    b.board[3:6, 0] = 2
    b.board[5, 5] = 1
    b.current_player = 1
    assert MinimaxPlayer(depth=4).choose_move(b) == 0


def test_minimax_stops_double_threat():
    b = Board()
    b.board[5, 2:4] = 2
    b.current_player = 1
    assert MinimaxPlayer(depth=4).choose_move(b) in (1, 4)


def test_minimax_always_returns_valid_move():
    b = Board()
    for _ in range(6):
        b.drop_piece(3)
    assert MinimaxPlayer(depth=4).choose_move(b) in b.valid_moves()


def test_minimax_beats_random_player():
    from game.players import RandomPlayer
    wins = 0
    for g in range(10):
        b = Board()
        players = {1: MinimaxPlayer(depth=2), 2: RandomPlayer()}
        while not b.is_game_over():
            b.drop_piece(players[b.current_player].choose_move(b))
        if b.check_winner() == 1:
            wins += 1
    assert wins >= 9
