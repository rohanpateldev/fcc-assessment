
"""
Dice Game Simulation
Author: Rohan Patel
Email: rohanpatel.dev@outlook.com
Date: September 3, 2025
"""

from simulator import GameSimulator

NUM_SIMULATIONS = 10000
NUM_DICE = 5


def main():
    print("=" * 50)
    print("DICE GAME SIMULATION")
    print("=" * 50)
    print()

    simulator = GameSimulator(NUM_SIMULATIONS, NUM_DICE)
    simulator.run_simulations()

    print("-" * 50)
    print("RESULTS")
    print("-" * 50)
    simulator.display_results()
    simulator.display_statistics()


if __name__ == "__main__":
    main()
