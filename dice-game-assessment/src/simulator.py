import time
from collections import defaultdict
from typing import Dict

from dice_game import DiceGame


class GameSimulator:
    """
    Handles multiple game simulations and statistics tracking.
    """

    def __init__(self, num_simulations: int = 10000, num_dice: int = 5):
        """
        Initialize simulator with configuration
        """
        self.num_simulations = num_simulations
        self.num_dice = num_dice
        self.score_distribution = defaultdict(int)
        self.execution_time = 0.0
        self.all_scores = []

    def run_simulations(self):
        """
        Run all simulations and collect statistics.
        """
        print(f"Running {self.num_simulations} simulations...")
        start_time = time.time()

        for i in range(self.num_simulations):
            game = DiceGame(self.num_dice)
            score = game.play_game()

            self.score_distribution[score] += 1
            self.all_scores.append(score)

            if (i + 1) % 1000 == 0:
                print(f"  Completed {i + 1} simulations...")

        self.execution_time = time.time() - start_time
        print(f"Simulations complete!\n")

    def display_results(self):
        """
        Display the simulation results in a formatted manner.
        """
        print(f"Number of simulations was {self.num_simulations} using {self.num_dice} dice.")

        for score in sorted(self.score_distribution.keys()):
            count = self.score_distribution[score]
            frequency = count / self.num_simulations
            print(f"Total {score} occurs {frequency:.2f} occurred {float(count):.1f} times.")

        print(f"Total simulation took {self.execution_time:.1f} seconds.")

    def get_statistics(self) -> Dict:
        """
        Calculate additional statistics about the simulations.
        Returns: Dictionary containing statistics
        """
        if not self.all_scores:
            return {}

        avg_score = sum(self.all_scores) / len(self.all_scores)
        min_score = min(self.all_scores)
        max_score = max(self.all_scores)

        most_common_score = max(
            self.score_distribution.keys(),
            key=lambda k: self.score_distribution[k]
        )

        return {
            'average': avg_score,
            'minimum': min_score,
            'maximum': max_score,
            'most_common': most_common_score,
            'most_common_count': self.score_distribution[most_common_score],
            'unique_scores': len(self.score_distribution)
        }

    def display_statistics(self):
        """
        Display additional statistics.
        """
        stats = self.get_statistics()
        if stats:
            print("\nAdditional Statistics:")
            print("-" * 40)
            print(f"Average Score: {stats['average']:.2f}")
            print(f"Minimum Score: {stats['minimum']}")
            print(f"Maximum Score: {stats['maximum']}")
            print(f"Most Common Score: {stats['most_common']} "
                  f"(occurred {stats['most_common_count']} times)")
            print(f"Number of Unique Scores: {stats['unique_scores']}")