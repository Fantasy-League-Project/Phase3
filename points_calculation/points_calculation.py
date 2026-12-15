
class PointsCalculator:

    def __init__(self, scoring_rule):
        self.scoring_rule = scoring_rule
        self.round_stats = {}
        self.round_points = {}

    # Calculate points for a player
    def calculate_player_points(self, stats):

        points = 0

        points += stats.get("runs", 0) * self.scoring_rule.get_rule("run")
        points += stats.get("fours", 0) * self.scoring_rule.get_rule("four")
        points += stats.get("sixes", 0) * self.scoring_rule.get_rule("six")
        points += stats.get("wickets", 0) * self.scoring_rule.get_rule("wicket")
        points += stats.get("catches", 0) * self.scoring_rule.get_rule("catch")
        points += stats.get("stumpings", 0) * self.scoring_rule.get_rule("stumping")
        points += stats.get("run_outs", 0) * self.scoring_rule.get_rule("run_out")

        runs = stats.get("runs", 0)

        # Fifty and hundred bonus
        if 50 <= runs < 100:
            points += self.scoring_rule.get_rule("fifty")

        elif runs >= 100:
            points += self.scoring_rule.get_rule("hundred")

        # Duck penalty
        if runs == 0 and stats.get("played", False):
            points += self.scoring_rule.get_rule("duck")

        return points

    # Record player statistics for a round
    def record_round_player(self, round_name, player_id, stats):

        if round_name not in self.round_stats:
            self.round_stats[round_name] = {}
            self.round_points[round_name] = {}

        if player_id in self.round_stats[round_name]:
            raise ValueError(
                f"Player '{player_id}' already recorded in round '{round_name}'."
            )

        points = self.calculate_player_points(stats)

        self.round_stats[round_name][player_id] = stats.copy()
        self.round_points[round_name][player_id] = points

        return points

    # Get points for a player in a specific round
    def get_player_round_points(self, round_name, player_id):
        return self.round_points.get(round_name, {}).get(player_id, 0)

    # Get all recorded round names in order
    def get_rounds(self):
        return list(self.round_points.keys())

    # Calculate total points across all rounds
    def get_player_total_points(self, player_id):

        total = 0

        for players_in_round in self.round_points.values():
            total += players_in_round.get(player_id, 0)

        return total

    # Display round-wise points
    def display_round_points(self):

        if not self.round_points:
            print("\nNo round data available.")
            return

        for round_name, players in self.round_points.items():

            print(f"\n========== {round_name} ==========")

            for player_id, points in players.items():
                print(f"Player ID: {player_id} | Points: {points}")
