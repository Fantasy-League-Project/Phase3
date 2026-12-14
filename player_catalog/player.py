
class Player:

    def __init__(self, player_id, name, country, team,
                 role, batting_style, bowling_style, status):
        self.player_id = player_id
        self.name = name
        self.country = country
        self.team = team
        self.role = role
        self.batting_style = batting_style
        self.bowling_style = bowling_style
        self.status = status

    def display_info(self):
        print("Player ID:", self.player_id)
        print("Name:", self.name)
        print("Country:", self.country)
        print("Team:", self.team)
        print("Role:", self.role)
        print("Batting Style:", self.batting_style)
        print("Bowling Style:", self.bowling_style)
        print("Status:", self.status)

    def to_dict(self):
        return {
            "player_id": self.player_id,
            "name": self.name,
            "country": self.country,
            "team": self.team,
            "role": self.role,
            "batting_style": self.batting_style,
            "bowling_style": self.bowling_style,
            "status": self.status
        }
