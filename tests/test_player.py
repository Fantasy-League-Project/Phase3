from player_catalog.player import Player

player1 = Player(
    "P001",
    "Virat Kohli",
    "India",
    "RCB",
    "Batsman",
    "Right Hand",
    "None",
    "Active"
)

player1.display_info()

print(player1.to_dict())