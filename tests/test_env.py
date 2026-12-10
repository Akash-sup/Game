import numpy as np
from gymnasium.utils.env_checker import check_env

from game.env import Connect4Env, board_to_obs
from game.board import Board
from game.players import RandomPlayer


def test_env_passes_gymnasium_checker():
    check_env(Connect4Env(), skip_render_check=True)


def test_reset_gives_valid_observation():
    env = Connect4Env()
    obs, _ = env.reset(seed=1)
    assert obs.shape == (42,)
    assert obs.dtype == np.float32
    assert env.action_masks().sum() == 7


def test_observation_is_from_agent_view():
    b = Board()
    b.drop_piece(3)
    assert board_to_obs(b, 1)[5 * 7 + 3] == 1.0
    assert board_to_obs(b, 2)[5 * 7 + 3] == -1.0


def test_invalid_move_ends_episode_with_penalty():
    env = Connect4Env()
    env.reset(seed=0)
    env.board.board[:, 0] = 1
    _, reward, terminated, _, info = env.step(0)
    assert reward == -1.0
    assert terminated
    assert info["result"] == "invalid"


def test_winning_move_gives_reward():
    env = Connect4Env()
    env.reset(seed=0)
    env.board = Board()
    env.agent = 1
    env.board.board[3:6, 6] = 1
    _, reward, terminated, _, info = env.step(6)
    assert reward == 1.0
    assert terminated
    assert info["result"] == "win"


def test_random_episodes_finish():
    env = Connect4Env(opponents=[RandomPlayer()])
    for seed in range(20):
        env.reset(seed=seed)
        done = False
        while not done:
            action = int(np.random.choice(np.flatnonzero(env.action_masks())))
            _, reward, done, _, _ = env.step(action)
        assert reward in (-1.0, 0.0, 1.0)
