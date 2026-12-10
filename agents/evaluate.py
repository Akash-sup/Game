import argparse
import csv
import os
import random

from game.board import Board
from game.minimax import MinimaxPlayer
from game.players import RandomPlayer, RulePlayer


def play_game(first, second, opening_moves):
    board = Board()
    players = {1: first, 2: second}
    for _ in range(opening_moves):
        board.drop_piece(random.choice(board.valid_moves()))
    while not board.is_game_over():
        board.drop_piece(players[board.current_player].choose_move(board))
    return board.check_winner()


def play_match(a, b, games, opening_moves):
    wins = draws = losses = 0
    for g in range(games):
        if g % 2 == 0:
            winner = play_game(a, b, opening_moves)
            a_id = 1
        else:
            winner = play_game(b, a, opening_moves)
            a_id = 2
        if winner == 0:
            draws += 1
        elif winner == a_id:
            wins += 1
        else:
            losses += 1
    return wins, draws, losses


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--games", type=int, default=200)
    parser.add_argument("--opening", type=int, default=2)
    parser.add_argument("--model", default="models/ppo_connect4.zip")
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()

    random.seed(args.seed)

    opponents = {
        "Random": RandomPlayer(),
        "Rule-based": RulePlayer(),
        "Minimax depth 2": MinimaxPlayer(depth=2),
        "Minimax depth 4": MinimaxPlayer(depth=4),
    }
    agents = {"Rule-based": RulePlayer(), "Minimax depth 4": MinimaxPlayer(depth=4)}
    if os.path.exists(args.model):
        from agents.ppo_player import PPOPlayer
        agents = {"PPO agent": PPOPlayer(args.model), **agents}
    else:
        print(f"No model at {args.model}, skipping the PPO agent")

    rows = []
    for agent_name, agent in agents.items():
        for opp_name, opp in opponents.items():
            if agent_name == opp_name:
                continue
            wins, draws, losses = play_match(agent, opp, args.games, args.opening)
            rate = 100 * wins / args.games
            rows.append([agent_name, opp_name, wins, draws, losses, f"{rate:.1f}"])
            print(f"{agent_name:16} vs {opp_name:16} W {wins:4}  D {draws:4}  L {losses:4}  win rate {rate:5.1f}%")

    os.makedirs("results", exist_ok=True)
    with open("results/results.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["agent", "opponent", "wins", "draws", "losses", "win_rate_percent"])
        writer.writerows(rows)
    print("Saved results/results.csv")


if __name__ == "__main__":
    main()
