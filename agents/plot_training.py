import argparse

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--log", default="results/train_log_seed0/progress.csv")
    parser.add_argument("--out", default="results/training_curve.png")
    args = parser.parse_args()

    data = pd.read_csv(args.log)
    data = data.dropna(subset=["rollout/ep_rew_mean"])

    plt.figure(figsize=(8, 4.5))
    plt.plot(data["time/total_timesteps"], data["rollout/ep_rew_mean"], color="#2a6fdb")
    plt.axhline(0, color="gray", linewidth=0.8)
    plt.xlabel("Training steps")
    plt.ylabel("Average reward per game")
    plt.title("PPO training progress (+1 win, 0 draw, -1 loss)")
    plt.ylim(-1, 1)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(args.out, dpi=120)
    print(f"Saved {args.out}")


if __name__ == "__main__":
    main()
