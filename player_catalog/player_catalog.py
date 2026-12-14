
from player_catalog.player import Player


class PlayerCatalog:

    def __init__(self):
        # Stores Player objects using player IDs as keys
        self.players = {}

    # Add a player to the catalog
    def add_player(self, player):

        # Validate player object
        if not isinstance(player, Player):
            raise TypeError("Only Player objects can be added")

        # Prevent duplicate player IDs
        if player.player_id in self.players:
            raise ValueError("Player ID already exists")

        # Add player to catalog
        self.players[player.player_id] = player

    # Retrieve player using ID
    def get_player(self, player_id):

        player = self.players.get(player_id)

        if player is None:
            print("Error: Player does not exist.")

        return player

    # Retrieve all players
    def get_all_players(self):

        return list(self.players.values())

    # Display all players
    def display_players(self):

        print("\n========== PLAYER CATALOG ==========")

        if not self.players:
            print("No players available.")
            return

        for player in self.players.values():
            player.display_info()
            print("------------------------")

    # Remove player using ID
    def remove_player(self, player_id):

        removed_player = self.players.pop(player_id, None)

        if removed_player is None:
            print("Player not found.")

        return removed_player
