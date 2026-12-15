
import unittest
from unittest.mock import patch

from .league_engine import LeagueEngine

from player_catalog.player import Player
from player_catalog.player_catalog import PlayerCatalog

from fantasy_team.fantasy_team import FantasyTeam

from points_calculation.points_calculation import PointsCalculator
from points_calculation.scoring_rule import ScoringRule


class TestLeagueEngine(unittest.TestCase):

    def setUp(self):

        self.catalog = PlayerCatalog()
        self.scoring_rule = ScoringRule()
        self.calculator = PointsCalculator(self.scoring_rule)

        self.engine = LeagueEngine(
            self.catalog,
            self.scoring_rule,
            self.calculator
        )

        self.player1 = Player(
            "P101", "Virat Kohli", "India", "RCB",
            "Batsman", "Right-hand bat",
            "Right-arm medium", "Active"
        )

        self.player2 = Player(
            "P102", "Rohit Sharma", "India", "MI",
            "Batsman", "Right-hand bat",
            "Right-arm off-break", "Active"
        )

        self.catalog.add_player(self.player1)
        self.catalog.add_player(self.player2)

    # Test team registration
    def test_register_team(self):

        team = self.engine.register_team("Dream XI", "Jatin")

        self.assertEqual(team.team_name, "Dream XI")
        self.assertEqual(team.user_name, "Jatin")

    # Test empty team name
    def test_empty_team_name(self):

        with self.assertRaises(ValueError):
            self.engine.register_team("", "Jatin")

    # Test duplicate user registration
    def test_duplicate_user(self):

        self.engine.register_team("Dream XI", "Jatin")

        with self.assertRaises(ValueError):
            self.engine.register_team("Super XI", "Jatin")

    # Test duplicate team name
    def test_duplicate_team_name(self):

        self.engine.register_team("Dream XI", "Jatin")

        with self.assertRaises(ValueError):
            self.engine.register_team("dream xi", "Rahul")

    # Test retrieving team
    def test_get_team(self):

        self.engine.register_team("Dream XI", "Jatin")

        team = self.engine.get_team("Jatin")

        self.assertIsNotNone(team)
        self.assertEqual(team.team_name, "Dream XI")

    # Test retrieving all teams
    def test_get_all_teams(self):

        self.engine.register_team("Dream XI", "Jatin")
        self.engine.register_team("Super XI", "Rahul")

        self.assertEqual(len(self.engine.get_all_teams()), 2)

    # Test adding player to team
    def test_add_player_to_team(self):

        self.engine.register_team("Dream XI", "Jatin")

        player = self.engine.add_player_to_team("Jatin", "P101")

        self.assertEqual(player, self.player1)

    # Test adding player to nonexistent team
    def test_add_player_to_missing_team(self):

        with self.assertRaises(ValueError):
            self.engine.add_player_to_team("Unknown", "P101")

    # Test adding nonexistent player
    def test_add_missing_player(self):

        self.engine.register_team("Dream XI", "Jatin")

        with self.assertRaises(ValueError):
            self.engine.add_player_to_team("Jatin", "P999")

    # Test removing player from team
    def test_remove_player_from_team(self):

        self.engine.register_team("Dream XI", "Jatin")
        self.engine.add_player_to_team("Jatin", "P101")

        result = self.engine.remove_player_from_team("Jatin", "P101")

        self.assertTrue(result)

    # Test removing player not selected
    def test_remove_missing_player_from_team(self):

        self.engine.register_team("Dream XI", "Jatin")

        with self.assertRaises(ValueError):
            self.engine.remove_player_from_team("Jatin", "P101")

    # Test recording player performance
    def test_record_player_performance(self):

        result = self.engine.record_player_performance(
            "Round 1",
            "P101",
            {"runs": 30}
        )

        self.assertEqual(result, 30)

    # Test recording performance for missing player
    def test_record_missing_player_performance(self):

        with self.assertRaises(ValueError):
            self.engine.record_player_performance(
                "Round 1",
                "P999",
                {"runs": 30}
            )

    # Test duplicate performance record
    def test_duplicate_performance(self):

        self.engine.record_player_performance(
            "Round 1", "P101", {"runs": 30}
        )

        with self.assertRaises(ValueError):
            self.engine.record_player_performance(
                "Round 1", "P101", {"runs": 40}
            )

    # Test calculating team points
    def test_calculate_team_points(self):

        team = self.engine.register_team("Dream XI", "Jatin")

        self.engine.add_player_to_team("Jatin", "P101")

        self.engine.record_player_performance(
            "Round 1", "P101", {"runs": 30}
        )

        result = self.engine.calculate_team_points(team)

        self.assertEqual(result, 30)

    # Test empty leaderboard
    def test_empty_leaderboard(self):

        result = self.engine.generate_leaderboard()

        self.assertEqual(result, [])

    # Test leaderboard generation
    def test_generate_leaderboard(self):

        self.engine.register_team("Dream XI", "Jatin")
        self.engine.register_team("Super XI", "Rahul")

        self.engine.add_player_to_team("Jatin", "P101")
        self.engine.add_player_to_team("Rahul", "P102")

        self.engine.record_player_performance(
            "Round 1", "P101", {"runs": 50}
        )

        self.engine.record_player_performance(
            "Round 1", "P102", {"runs": 30}
        )

        result = self.engine.generate_leaderboard()

        self.assertEqual(result[0][0].team_name, "Dream XI")
        self.assertEqual(result[0][1], 60)

    # Test simulation without registered teams
    def test_simulate_without_teams(self):

        with self.assertRaises(ValueError):
            self.engine.simulate_round("Round 1")

    # Test simulation without selected players
    def test_simulate_without_players(self):

        self.engine.register_team("Dream XI", "Jatin")

        with self.assertRaises(ValueError):
            self.engine.simulate_round("Round 1")

    # Test successful round simulation
    @patch("league_engine.league_engine.random.choice")
    @patch("league_engine.league_engine.random.choices")
    @patch("league_engine.league_engine.random.randint")
    def test_simulate_round(self, mock_randint, mock_choices, mock_choice):

        self.engine.register_team("Dream XI", "Jatin")
        self.engine.add_player_to_team("Jatin", "P101")

        mock_randint.return_value = 0
        mock_choice.return_value = 0
        mock_choices.side_effect = lambda population, weights: [population[0]]

        result = self.engine.simulate_round("Round 1")

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0][0], self.player1)

    # Test team points when no players are selected
    def test_team_points_empty(self):

        team = self.engine.register_team("Dream XI", "Jatin")

        result = self.engine.calculate_team_points(team)

        self.assertEqual(result, 0)

    # Test maximum team size is 5 across engine and FantasyTeam
    def test_max_team_size_five(self):
        extra_ids = ["P103", "P104", "P105", "P106"]
        for pid in extra_ids:
            self.catalog.add_player(
                Player(pid, f"Player {pid}", "India", "MI", "Batsman", "Right Hand", "None", "Active")
            )

        team = self.engine.register_team("Dream XI", "Jatin")
        for pid in ["P101", "P102", "P103", "P104", "P105"]:
            self.engine.add_player_to_team("Jatin", pid)

        self.assertEqual(team.get_team_size(), 5)

        with self.assertRaises(ValueError):
            self.engine.add_player_to_team("Jatin", "P106")

    # Test simulate_round does not partially mutate round if a player is already recorded
    def test_simulate_round_no_partial_mutation(self):
        self.engine.register_team("Dream XI", "Jatin")
        self.engine.add_player_to_team("Jatin", "P102")
        self.engine.add_player_to_team("Jatin", "P101")

        self.engine.record_player_performance("Round 1", "P101", {"runs": 25})

        with self.assertRaises(ValueError):
            self.engine.simulate_round("Round 1")

        self.assertNotIn("P102", self.calculator.round_stats["Round 1"])

    # Test round-wise team standings & round winners vs overall leaderboard
    def test_generate_round_leaderboard(self):
        self.engine.register_team("Dream XI", "Jatin")
        self.engine.register_team("Super XI", "Rahul")

        self.engine.add_player_to_team("Jatin", "P101")
        self.engine.add_player_to_team("Rahul", "P102")

        # Round 1: Rahul wins
        self.engine.record_player_performance("Round 1", "P101", {"runs": 10})
        self.engine.record_player_performance("Round 1", "P102", {"runs": 40})

        # Round 2: Jatin wins and takes overall lead
        self.engine.record_player_performance("Round 2", "P101", {"runs": 60})
        self.engine.record_player_performance("Round 2", "P102", {"runs": 5})

        r1 = self.engine.generate_round_leaderboard("Round 1")
        r2 = self.engine.generate_round_leaderboard("Round 2")
        overall = self.engine.generate_leaderboard()

        self.assertEqual(r1[0][0].team_name, "Super XI")
        self.assertEqual(r1[0][1], 40)
        self.assertEqual(r2[0][0].team_name, "Dream XI")
        self.assertEqual(r2[0][1], 70)
        self.assertEqual(overall[0][0].team_name, "Dream XI")
        self.assertEqual(overall[0][1], 80)


if __name__ == "__main__":
    unittest.main()
