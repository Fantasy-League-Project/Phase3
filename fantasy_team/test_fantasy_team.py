
import unittest

from .fantasy_team import FantasyTeam
from player_catalog.player import Player


class TestFantasyTeam(unittest.TestCase):

    def setUp(self):
        self.team = FantasyTeam("Dream XI", "Jatin")

        self.player1 = Player(
            101, "Virat Kohli", "India", "RCB",
            "Batsman", "Right-hand bat",
            "Right-arm medium", "Active"
        )

        self.player2 = Player(
            102, "Rohit Sharma", "India", "MI",
            "Batsman", "Right-hand bat",
            "Right-arm off-break", "Active"
        )

        self.player3 = Player(
            103, "Jasprit Bumrah", "India", "MI",
            "Bowler", "Right-hand bat",
            "Right-arm fast", "Active"
        )

        self.player4 = Player(
            104, "Ravindra Jadeja", "India", "CSK",
            "All-rounder", "Left-hand bat",
            "Left-arm orthodox", "Active"
        )

        self.player5 = Player(
            105, "KL Rahul", "India", "LSG",
            "Wicketkeeper", "Right-hand bat",
            "None", "Active"
        )

        self.player6 = Player(
            106, "Shubman Gill", "India", "GT",
            "Batsman", "Right-hand bat",
            "Right-arm off-break", "Active"
        )

    # Test team creation
    def test_team_creation(self):
        self.assertEqual(self.team.team_name, "Dream XI")
        self.assertEqual(self.team.user_name, "Jatin")
        self.assertEqual(self.team.get_team_size(), 0)

    # Test adding a player
    def test_add_player(self):
        result = self.team.add_player(self.player1)

        self.assertTrue(result)
        self.assertEqual(self.team.get_team_size(), 1)

    # Test adding invalid player
    def test_invalid_player(self):
        with self.assertRaises(TypeError):
            self.team.add_player("Virat Kohli")

    # Test adding duplicate player
    def test_duplicate_player(self):
        self.team.add_player(self.player1)

        duplicate = Player(
            101, "Another Player", "India", "MI",
            "Batsman", "Right-hand bat",
            "Right-arm medium", "Active"
        )

        with self.assertRaises(ValueError):
            self.team.add_player(duplicate)

        self.assertEqual(self.team.get_team_size(), 1)

    # Test maximum team size
    def test_maximum_team_size(self):
        self.team.add_player(self.player1)
        self.team.add_player(self.player2)
        self.team.add_player(self.player3)
        self.team.add_player(self.player4)
        self.team.add_player(self.player5)

        with self.assertRaises(ValueError):
            self.team.add_player(self.player6)

        self.assertEqual(self.team.get_team_size(), 5)

    # Test removing an existing player
    def test_remove_player(self):
        self.team.add_player(self.player1)

        result = self.team.remove_player(101)

        self.assertTrue(result)
        self.assertEqual(self.team.get_team_size(), 0)

    # Test removing a missing player
    def test_remove_missing_player(self):
        result = self.team.remove_player(999)

        self.assertFalse(result)

    # Test retrieving player by ID
    def test_get_player_by_id(self):
        self.team.add_player(self.player1)

        result = self.team.get_player_by_id(101)

        self.assertEqual(result, self.player1)

    # Test independent copy of players
    def test_get_players_copy(self):
        self.team.add_player(self.player1)

        players = self.team.get_players()
        players.clear()

        self.assertEqual(self.team.get_team_size(), 1)


if __name__ == "__main__":
    unittest.main()
