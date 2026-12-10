import numpy as np


class Board:
    ROWS = 6
    COLS = 7

    def __init__(self):
        self.board = np.zeros((self.ROWS, self.COLS), dtype=int)
        self.current_player = 1

    def valid_moves(self):
        return [col for col in range(self.COLS) if self.board[0][col] == 0]

    def drop_piece(self, col):
        if col not in self.valid_moves():
            raise ValueError(f"Column {col} is full or invalid")

        for row in range(self.ROWS - 1, -1, -1):
            if self.board[row][col] == 0:
                self.board[row][col] = self.current_player
                break

        self.current_player = 3 - self.current_player

    def copy(self):
        new_board = Board()
        new_board.board = self.board.copy()
        new_board.current_player = self.current_player
        return new_board

    def check_winner(self):
        for player in (1, 2):
            m = self.board == player
            if (m[:, :-3] & m[:, 1:-2] & m[:, 2:-1] & m[:, 3:]).any():
                return player
            if (m[:-3, :] & m[1:-2, :] & m[2:-1, :] & m[3:, :]).any():
                return player
            if (m[:-3, :-3] & m[1:-2, 1:-2] & m[2:-1, 2:-1] & m[3:, 3:]).any():
                return player
            if (m[3:, :-3] & m[2:-1, 1:-2] & m[1:-2, 2:-1] & m[:-3, 3:]).any():
                return player
        return 0

    def is_draw(self):
        return self.check_winner() == 0 and len(self.valid_moves()) == 0

    def is_game_over(self):
        return self.check_winner() != 0 or self.is_draw()

    def __str__(self):
        symbols = {0: ".", 1: "X", 2: "O"}
        return "\n".join(
            " ".join(symbols[cell] for cell in row) for row in self.board
        )


if __name__ == "__main__":
    b = Board()
    b.drop_piece(3)
    b.drop_piece(3)
    b.drop_piece(4)
    print(b)
    print("Next to move:", b.current_player)