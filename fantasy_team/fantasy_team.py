
from player_catalog.player import Player


class FantasyTeam:

    MAX_PLAYERS = 5

    def __init__(self, team_name, user_name):
        self.team_name = team_name
        self.user_name = user_name
        self.players = []

    # Add player to fantasy team
    def add_player(self, player):

        if not isinstance(player, Player):
            raise TypeError("Only Player objects can be added")

        if len(self.players) >= self.MAX_PLAYERS:
            raise ValueError(
                f"Fantasy team cannot have more than {self.MAX_PLAYERS} players"
            )

        for existing_player in self.players:
            if existing_player.player_id == player.player_id:
                raise ValueError("Player already selected")

        self.players.append(player)
        return True

    # Remove player using player ID
    def remove_player(self, player_id):

        for player in self.players:
            if player.player_id == player_id:
                self.players.remove(player)
                return True

        return False

    # Retrieve all selected players
    def get_players(self):
        return self.players.copy()

    # Retrieve a particular player
    def get_player_by_id(self, player_id):

        for player in self.players:
            if player.player_id == player_id:
                return player

        return None

    # Get total team size
    def get_team_size(self):
        return len(self.players)

    # Display fantasy team
    def display_team(self):

        print("\n========== FANTASY TEAM ==========")
        print("Team Name:", self.team_name)
        print("User Name:", self.user_name)
        print("Total Players:", len(self.players))

        for player in self.players:
            print(
                player.player_id,
                "-",
                player.name,
                "-",
                player.role
            )
