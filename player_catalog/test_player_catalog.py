
import unittest

from .player import Player
from .player_catalog import PlayerCatalog


class TestPlayerCatalog(unittest.TestCase):

    def setUp(self):
        self.catalog = PlayerCatalog()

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

    # Test adding a player
    def test_add_player(self):
        self.catalog.add_player(self.player1)

        self.assertEqual(
            self.catalog.get_player(101),
            self.player1
        )

    # Test invalid player object
    def test_invalid_player(self):
        with self.assertRaises(TypeError):
            self.catalog.add_player("Virat Kohli")

    # Test duplicate player ID
    def test_duplicate_player(self):
        self.catalog.add_player(self.player1)

        duplicate = Player(
            101, "Another Player", "India", "MI",
            "Batsman", "Right-hand bat",
            "Right-arm medium", "Active"
        )

        with self.assertRaises(ValueError):
            self.catalog.add_player(duplicate)

        # Verify original player was not overwritten
        self.assertEqual(
            self.catalog.get_player(101),
            self.player1
        )

    # Test retrieving a missing player
    def test_missing_player(self):
        self.assertIsNone(self.catalog.get_player(999))

    # Test retrieving all players
    def test_get_all_players(self):
        self.catalog.add_player(self.player1)
        self.catalog.add_player(self.player2)

        self.assertEqual(
            len(self.catalog.get_all_players()),
            2
        )

    # Test empty catalog
    def test_empty_catalog(self):
        self.assertEqual(
            self.catalog.get_all_players(),
            []
        )

    # Test removing a player
    def test_remove_player(self):
        self.catalog.add_player(self.player1)

        result = self.catalog.remove_player(101)

        self.assertEqual(result, self.player1)
        self.assertIsNone(self.catalog.get_player(101))

    # Test removing a missing player
    def test_remove_missing_player(self):
        self.assertIsNone(
            self.catalog.remove_player(999)
        )


if __name__ == "__main__":
    unittest.main()
