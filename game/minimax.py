import math

ROWS = 6
COLS = 7
MOVE_ORDER = [3, 2, 4, 1, 5, 0, 6]
WIN_SCORE = 1_000_000


def build_windows():
    windows = []
    for r in range(ROWS):
        for c in range(COLS):
            for dr, dc in [(0, 1), (1, 0), (1, 1), (-1, 1)]:
                end_r = r + 3 * dr
                end_c = c + 3 * dc
                if 0 <= end_r < ROWS and 0 <= end_c < COLS:
                    windows.append([(r + i * dr) * COLS + (c + i * dc) for i in range(4)])
    return windows


WINDOWS = build_windows()


def evaluate(cells, me):
    opponent = 3 - me
    score = 0
    for r in range(ROWS):
        cell = cells[r * COLS + 3]
        if cell == me:
            score += 3
        elif cell == opponent:
            score -= 3
    for window in WINDOWS:
        mine = 0
        theirs = 0
        for i in window:
            if cells[i] == me:
                mine += 1
            elif cells[i] == opponent:
                theirs += 1
        empty = 4 - mine - theirs
        if mine == 3 and empty == 1:
            score += 5
        elif mine == 2 and empty == 2:
            score += 2
        elif theirs == 3 and empty == 1:
            score -= 4
        elif theirs == 2 and empty == 2:
            score -= 1
    return score


class MinimaxPlayer:
    def __init__(self, depth=4):
        self.depth = depth

    def ordered_moves(self, board):
        valid = board.valid_moves()
        return [c for c in MOVE_ORDER if c in valid]

    def choose_move(self, board):
        me = board.current_player
        best_move = None
        best_score = -math.inf
        alpha = -math.inf
        for col in self.ordered_moves(board):
            child = board.copy()
            child.drop_piece(col)
            score = self.minimax(child, self.depth - 1, alpha, math.inf, False, me)
            if score > best_score:
                best_score = score
                best_move = col
            alpha = max(alpha, best_score)
        return best_move

    def minimax(self, board, depth, alpha, beta, maximizing, me):
        winner = board.check_winner()
        if winner == me:
            return WIN_SCORE + depth
        if winner != 0:
            return -WIN_SCORE - depth
        moves = self.ordered_moves(board)
        if not moves:
            return 0
        if depth == 0:
            return evaluate(board.board.ravel().tolist(), me)

        if maximizing:
            value = -math.inf
            for col in moves:
                child = board.copy()
                child.drop_piece(col)
                value = max(value, self.minimax(child, depth - 1, alpha, beta, False, me))
                alpha = max(alpha, value)
                if alpha >= beta:
                    break
            return value

        value = math.inf
        for col in moves:
            child = board.copy()
            child.drop_piece(col)
            value = min(value, self.minimax(child, depth - 1, alpha, beta, True, me))
            beta = min(beta, value)
            if alpha >= beta:
                break
        return value
