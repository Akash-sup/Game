import random


class RandomPlayer:
    def choose_move(self, board):
        return random.choice(board.valid_moves())


class RulePlayer:
    def choose_move(self, board):
        me = board.current_player
        opponent = 3 - me
        moves = board.valid_moves()

        for col in moves:
            test = board.copy()
            test.drop_piece(col)
            if test.check_winner() == me:
                return col

        for col in moves:
            test = board.copy()
            test.current_player = opponent
            test.drop_piece(col)
            if test.check_winner() == opponent:
                return col

        if 3 in moves:
            return 3

        return random.choice(moves)