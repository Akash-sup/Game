# Connect Four Reinforcement Learning Agent

A Connect Four game in Python with a Streamlit web app, where you can play against computer opponents of increasing strength, including a reinforcement learning agent (MaskablePPO) that learned to play by playing thousands of games.

## Opponents

| Opponent | How it plays |
|---|---|
| Random | Picks any legal column |
| Rule-based | Wins if it can, blocks if it must, otherwise prefers the center |
| Minimax (Easy / Medium / Hard) | Searches 2 / 4 / 6 moves ahead with alpha-beta pruning and a window-scoring heuristic |
| RL Agent (PPO) | Neural network policy trained with MaskablePPO (Stable-Baselines3 + sb3-contrib) |

## Results

| Agent | Opponent | Wins | Draws | Losses | Win rate |
|---|---|---|---|---|---|
| PPO agent | Random | 90 | 0 | 10 | 90.0% |
| PPO agent | Rule-based | 86 | 0 | 14 | 86.0% |
| PPO agent | Minimax depth 2 | 70 | 0 | 30 | 70.0% |
| PPO agent | Minimax depth 4 | 23 | 0 | 77 | 23.0% |
| Rule-based | Random | 99 | 0 | 1 | 99.0% |
| Rule-based | Minimax depth 2 | 6 | 0 | 94 | 6.0% |
| Rule-based | Minimax depth 4 | 0 | 0 | 100 | 0.0% |
| Minimax depth 4 | Random | 100 | 0 | 0 | 100.0% |
| Minimax depth 4 | Rule-based | 97 | 1 | 2 | 97.0% |
| Minimax depth 4 | Minimax depth 2 | 73 | 4 | 23 | 73.0% |

Each match is 100 games. Sides alternate, and every game starts with 2 random moves so the games differ.

![Training curve](results/training_curve.png)

## How the RL agent works

- **Environment** (`game/env.py`): a Gymnasium environment. The board is shown to the agent as 42 numbers (+1 = its own piece, -1 = opponent, 0 = empty). The action is a column (0 to 6).
- **Reward**: +1 for a win, -1 for a loss, 0 for a draw. No reward during the game.
- **Action masking**: full columns are masked out, so the agent never picks an illegal move.
- **Training opponents**: a mix of Random, Rule-based and Minimax depth 2. The agent's side and the first 0 to 2 moves are random, so it learns from many positions.
- **Algorithm**: MaskablePPO with a 2-layer (256, 256) neural network, trained for 2,000,000 (about 30 minutes on a laptop CPU) steps.

## Project structure

```
connect4-ai/
├── app.py                  Streamlit web app
├── game/
│   ├── board.py            Board, moves, win and draw checks
│   ├── players.py          Random and rule-based players
│   ├── minimax.py          Minimax with alpha-beta pruning
│   └── env.py              Gymnasium environment for RL
├── agents/
│   ├── train_ppo.py        Trains the PPO agent
│   ├── ppo_player.py       Loads the trained agent for play
│   ├── evaluate.py         Plays all agents against each other
│   └── plot_training.py    Draws the training curve
├── models/ppo_connect4.zip Trained agent
├── results/                Results table, training log and curve
└── tests/                  29 unit tests (pytest)
```

## How to run

```
pip install -r requirements.txt
streamlit run app.py
```

## Train and evaluate

```
python -m agents.train_ppo
python -m agents.evaluate
python -m agents.plot_training
```

## Run tests

```
python -m pytest
```

## Tech stack

Python, NumPy, Streamlit, Gymnasium, Stable-Baselines3, sb3-contrib, PyTorch, pytest
