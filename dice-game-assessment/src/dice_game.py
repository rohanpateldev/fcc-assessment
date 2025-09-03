import random
from typing import List, Tuple


class DiceGame:
    """
    Represents a single dice game instance.
    """

    def __init__(self, num_dice: int = 5):
        """
        Initialize a new game.
        """
        self.num_dice = num_dice
        self.remaining_dice = num_dice
        self.total_score = 0
        self.roll_history = []

    def roll_dice(self, count: int) -> List[int]:
        """
        Roll specified number of dice.
        Returns: List of die values (1-6)
        """
        return [random.randint(1, 6) for _ in range(count)]

    def process_roll(self, dice_values: List[int]) -> Tuple[int, int]:
        """
        Process a roll according to game rules.
        Returns: Tuple of (score_for_roll, dice_to_remove)
        """
        threes_count = dice_values.count(3)

        if threes_count > 0:
            return 0, threes_count
        else:
            lowest_value = min(dice_values)
            return lowest_value, 1

    def play_game(self) -> int:
        """
        Play a complete game until no dice remain.
        Returns: Final game score
        """
        self.remaining_dice = self.num_dice
        self.total_score = 0
        self.roll_history = []

        while self.remaining_dice > 0:
            # Roll remaining dice
            dice_values = self.roll_dice(self.remaining_dice)
            self.roll_history.append(dice_values.copy())

            # Process the roll
            round_score, dice_removed = self.process_roll(dice_values)

            # Update game state
            self.total_score += round_score
            self.remaining_dice -= dice_removed

        return self.total_score