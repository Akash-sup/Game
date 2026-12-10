from sb3_contrib import MaskablePPO

from game.env import board_to_mask, board_to_obs

DEFAULT_MODEL = "models/ppo_connect4.zip"


class PPOPlayer:
    def __init__(self, path=DEFAULT_MODEL):
        self.model = MaskablePPO.load(path, device="cpu")

    def choose_move(self, board):
        obs = board_to_obs(board, board.current_player)
        mask = board_to_mask(board)
        action, _ = self.model.predict(obs, action_masks=mask, deterministic=True)
        return int(action)
