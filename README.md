# FCC Assessment

## Problem: Dice Game Simulation
- Play with 5 dice, objective is lowest score
- If any 3's: remove all 3's, score 0
- If no 3's: remove lowest die, score its value
- Continue until no dice left
- Simulate 10,000 games and track scores

## Run

```bash
python dice-game-assessment/src/main.py
```

## Configure

Edit in `main.py`:

```python
NUM_SIMULATIONS = 10000
NUM_DICE = 5
```

## Structure

```
dice-game-assessment/
  └─ src/
     ├─ dice_game.py      # single-game rules
     ├─ simulator.py      # multi-run simulator + stats
     └─ main.py           # entry point (validates example, prints results)
```
