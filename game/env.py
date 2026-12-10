import random

import gymnasium as gym
import numpy as np
from gymnasium import spaces

from game.board import Board
from game.players import RandomPlayer


def board_to_obs(board, player):
    obs = np.zeros((Board.ROWS, Board.COLS), dtype=np.float32)
    obs[board.board == player] = 1.0
    obs[board.board == 3 - player] = -1.0
    return obs.flatten()


def board_to_mask(board):
    return np.array([board.board[0][c] == 0 for c in range(Board.COLS)], dtype=bool)


class Connect4Env(gym.Env):
    metadata = {"render_modes": ["human"]}

    def __init__(self, opponents=None, max_opening=2):
        super().__init__()
        self.opponents = opponents or [RandomPlayer()]
        self.max_opening = max_opening
        self.action_space = spaces.Discrete(Board.COLS)
        self.observation_space = spaces.Box(
            low=-1.0, high=1.0, shape=(Board.ROWS * Board.COLS,), dtype=np.float32
        )
        self.board = Board()
        self.agent = 1
        self.opponent = self.opponents[0]

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        if seed is not None:
            random.seed(seed)
        self.board = Board()
        self.opponent = self.opponents[self.np_random.integers(len(self.opponents))]
        self.agent = 1 if self.np_random.random() < 0.5 else 2
        for _ in range(self.np_random.integers(self.max_opening + 1)):
            self.board.drop_piece(random.choice(self.board.valid_moves()))
        if self.board.current_player != self.agent:
            self.board.drop_piece(self.opponent.choose_move(self.board))
        return board_to_obs(self.board, self.agent), {}

    def action_masks(self):
        return board_to_mask(self.board)

    def step(self, action):
        action = int(action)
        if action not in self.board.valid_moves():
            return board_to_obs(self.board, self.agent), -1.0, True, False, {"result": "invalid"}

        self.board.drop_piece(action)
        if self.board.check_winner() == self.agent:
            return board_to_obs(self.board, self.agent), 1.0, True, False, {"result": "win"}
        if self.board.is_draw():
            return board_to_obs(self.board, self.agent), 0.0, True, False, {"result": "draw"}

        self.board.drop_piece(self.opponent.choose_move(self.board))
        if self.board.check_winner() != 0:
            return board_to_obs(self.board, self.agent), -1.0, True, False, {"result": "loss"}
        if self.board.is_draw():
            return board_to_obs(self.board, self.agent), 0.0, True, False, {"result": "draw"}

        return board_to_obs(self.board, self.agent), 0.0, False, False, {}

    def render(self):
        print(self.board)
        print()
