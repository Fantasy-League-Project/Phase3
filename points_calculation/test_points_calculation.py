
import unittest

from .points_calculation import PointsCalculator


class MockScoringRule:

    def __init__(self):
        self.rules = {
            "run": 1,
            "four": 1,
            "six": 2,
            "wicket": 25,
            "catch": 8,
            "stumping": 12,
            "run_out": 12,
            "fifty": 10,
            "hundred": 20,
            "duck": -5
        }

    def get_rule(self, rule_name):
        return self.rules.get(rule_name, 0)


class TestPointsCalculator(unittest.TestCase):

    def setUp(self):
        self.scoring_rule = MockScoringRule()
        self.calculator = PointsCalculator(self.scoring_rule)

    # Test basic points calculation
    def test_basic_points(self):

        stats = {
            "runs": 30,
            "fours": 3,
            "sixes": 2,
            "wickets": 1,
            "catches": 1,
            "stumpings": 0,
            "run_outs": 0
        }

        result = self.calculator.calculate_player_points(stats)

        expected = 30 + 3 + 4 + 25 + 8

        self.assertEqual(result, expected)

    # Test fifty bonus
    def test_fifty_bonus(self):

        stats = {"runs": 50}

        result = self.calculator.calculate_player_points(stats)

        self.assertEqual(result, 60)

    # Test hundred bonus
    def test_hundred_bonus(self):

        stats = {"runs": 100}

        result = self.calculator.calculate_player_points(stats)

        self.assertEqual(result, 120)

    # Test duck penalty
    def test_duck_penalty(self):

        stats = {
            "runs": 0,
            "played": True
        }

        result = self.calculator.calculate_player_points(stats)

        self.assertEqual(result, -5)

    # Test player did not play
    def test_not_played(self):

        stats = {
            "runs": 0,
            "played": False
        }

        result = self.calculator.calculate_player_points(stats)

        self.assertEqual(result, 0)

    # Test recording player statistics
    def test_record_round_player(self):

        stats = {"runs": 30}

        result = self.calculator.record_round_player(
            "Round 1", 101, stats
        )

        self.assertEqual(result, 30)

        self.assertEqual(
            self.calculator.round_points["Round 1"][101], 30
        )

    # Test duplicate player entry
    def test_duplicate_player_record(self):

        stats = {"runs": 30}

        self.calculator.record_round_player(
            "Round 1", 101, stats
        )

        with self.assertRaises(ValueError):

            self.calculator.record_round_player(
                "Round 1", 101, stats
            )

    # Test cumulative points across rounds
    def test_player_total_points(self):

        self.calculator.record_round_player(
            "Round 1", 101, {"runs": 30}
        )

        self.calculator.record_round_player(
            "Round 2", 101, {"runs": 50}
        )

        result = self.calculator.get_player_total_points(101)

        self.assertEqual(result, 90)

    # Test missing player
    def test_missing_player_total(self):

        result = self.calculator.get_player_total_points(999)

        self.assertEqual(result, 0)

    # Test empty round data
    def test_empty_round_data(self):

        self.assertEqual(self.calculator.round_stats, {})
        self.assertEqual(self.calculator.round_points, {})

    # Test round-specific points and round list
    def test_player_round_points_and_get_rounds(self):
        self.calculator.record_round_player("Round 1", 101, {"runs": 20})
        self.calculator.record_round_player("Round 2", 101, {"runs": 50})

        self.assertEqual(self.calculator.get_rounds(), ["Round 1", "Round 2"])
        self.assertEqual(self.calculator.get_player_round_points("Round 1", 101), 20)
        self.assertEqual(self.calculator.get_player_round_points("Round 2", 101), 60)
        self.assertEqual(self.calculator.get_player_round_points("Round 3", 101), 0)


if __name__ == "__main__":
    unittest.main()
