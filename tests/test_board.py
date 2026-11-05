import pytest
from game.board import Board


def test_empty_board_has_no_winner():
    b = Board()
    assert b.check_winner() == 0
    assert not b.is_game_over()


def test_horizontal_win():
    b = Board()
    b.board[5, 0:4] = 1
    assert b.check_winner() == 1


def test_vertical_win():
    b = Board()
    b.board[2:6, 0] = 2
    assert b.check_winner() == 2


def test_diagonal_down_right_win():
    b = Board()
    for i in range(4):
        b.board[2 + i][1 + i] = 1
    assert b.check_winner() == 1


def test_diagonal_up_right_win():
    b = Board()
    for i in range(4):
        b.board[5 - i][i] = 2
    assert b.check_winner() == 2


def test_win_through_real_moves():
    b = Board()
    for col in [0, 0, 1, 1, 2, 2, 3]:
        b.drop_piece(col)
    assert b.check_winner() == 1
    assert b.is_game_over()


def test_full_column_is_rejected():
    b = Board()
    for _ in range(6):
        b.drop_piece(0)
    assert 0 not in b.valid_moves()
    with pytest.raises(ValueError):
        b.drop_piece(0)


def test_draw():
    b = Board()
    row_a = [1, 1, 2, 2, 1, 1, 2]
    row_b = [2, 2, 1, 1, 2, 2, 1]
    for r in range(6):
        b.board[r] = row_a if r % 2 == 0 else row_b
    assert b.check_winner() == 0
    assert b.valid_moves() == []
    assert b.is_draw()
    assert b.is_game_over()


def test_valid_moves_shrink():
    b = Board()
    assert len(b.valid_moves()) == 7
    for _ in range(6):
        b.drop_piece(0)
    assert len(b.valid_moves()) == 6
    assert 0 not in b.valid_moves()


def test_copy_is_independent():
    b = Board()
    c = b.copy()
    c.drop_piece(3)
    assert b.board[5][3] == 0
    assert c.board[5][3] == 1
    assert b.current_player == 1
    assert c.current_player == 2