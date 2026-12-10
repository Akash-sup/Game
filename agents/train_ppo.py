import argparse
import os
import time

from sb3_contrib import MaskablePPO
from sb3_contrib.common.wrappers import ActionMasker
from stable_baselines3.common.logger import configure
from stable_baselines3.common.monitor import Monitor
from stable_baselines3.common.vec_env import DummyVecEnv

from game.env import Connect4Env
from game.minimax import MinimaxPlayer
from game.players import RandomPlayer, RulePlayer


def get_mask(env):
    return env.unwrapped.action_masks()


def make_env(seed):
    def init():
        opponents = [RandomPlayer(), RulePlayer(), RulePlayer(), MinimaxPlayer(depth=2), MinimaxPlayer(depth=2)]
        env = Connect4Env(opponents=opponents)
        env = Monitor(env)
        env = ActionMasker(env, get_mask)
        env.reset(seed=seed)
        return env
    return init


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--steps", type=int, default=2_000_000)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--envs", type=int, default=4)
    parser.add_argument("--out", default="models/ppo_connect4")
    args = parser.parse_args()

    os.makedirs("models", exist_ok=True)
    os.makedirs("results", exist_ok=True)

    env = DummyVecEnv([make_env(args.seed + i) for i in range(args.envs)])

    model = MaskablePPO(
        "MlpPolicy",
        env,
        learning_rate=3e-4,
        n_steps=1024,
        batch_size=256,
        n_epochs=10,
        gamma=0.99,
        ent_coef=0.01,
        policy_kwargs={"net_arch": [256, 256]},
        seed=args.seed,
        device="cpu",
        verbose=0,
    )
    model.set_logger(configure(f"results/train_log_seed{args.seed}", ["stdout", "csv"]))

    start = time.time()
    model.learn(total_timesteps=args.steps)
    model.save(args.out)
    minutes = (time.time() - start) / 60
    print(f"Saved {args.out}.zip after {args.steps} steps in {minutes:.1f} minutes")


if __name__ == "__main__":
    main()
