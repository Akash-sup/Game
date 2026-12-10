from game.board import Board
from game.players import RandomPlayer, RulePlayer


def almost_full_board(open_col):
    b = Board()
    row_a = [1, 1, 2, 2, 1, 1, 2]
    row_b = [2, 2, 1, 1, 2, 2, 1]
    for r in range(Board.ROWS):
        b.board[r] = row_a if r % 2 == 0 else row_b
    b.board[:, open_col] = 0
    return b


def test_random_player_returns_valid_move():
    b = Board()
    for _ in range(6):
        b.drop_piece(0)
    player = RandomPlayer()
    for _ in range(100):
        assert player.choose_move(b) in b.valid_moves()


def test_rule_player_takes_center_on_empty_board():
    assert RulePlayer().choose_move(Board()) == 3


def test_rule_player_takes_win():
    b = Board()
    b.board[3:6, 6] = 1
    b.current_player = 1
    assert RulePlayer().choose_move(b) == 6


def test_rule_player_blocks_opponent():
    b = Board()
    b.board[3:6, 0] = 2
    b.current_player = 1
    assert RulePlayer().choose_move(b) == 0


def test_rule_player_prefers_win_over_block():
    b = Board()
    b.board[3:6, 0] = 2
    b.board[3:6, 6] = 1
    b.current_player = 1
    assert RulePlayer().choose_move(b) == 6


def test_players_use_last_open_column():
    b = almost_full_board(2)
    assert b.valid_moves() == [2]
    assert RandomPlayer().choose_move(b) == 2
    assert RulePlayer().choose_move(b) == 2


def test_rule_player_never_returns_full_column():
    b = Board()
    for _ in range(6):
        b.drop_piece(3)
    for _ in range(50):
        assert RulePlayer().choose_move(b) in b.valid_moves()
