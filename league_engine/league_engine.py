import random
from fantasy_team.fantasy_team import FantasyTeam


class LeagueEngine:
    MAX_TEAM_SIZE = FantasyTeam.MAX_PLAYERS

    def __init__(self, catalog, scoring_rule, points_calculator):
        self.catalog = catalog
        self.scoring_rule = scoring_rule
        self.points_calculator = points_calculator
        self.teams = {}  # user_name -> FantasyTeam

    # ----------------------------------------------------------
    # TEAM REGISTRATION & RETRIEVAL
    # ----------------------------------------------------------

    def register_team(self, team_name, user_name):
        team_name = team_name.strip()
        user_name = user_name.strip()

        if not team_name or not user_name:
            raise ValueError("Team name and user name cannot be empty.")

        if user_name in self.teams:
            raise ValueError(f"User '{user_name}' already has a registered team.")

        for existing_team in self.teams.values():
            if existing_team.team_name.lower() == team_name.lower():
                raise ValueError(f"Team name '{team_name}' is already taken.")

        team = FantasyTeam(team_name, user_name)
        self.teams[user_name] = team
        return team

    def get_team(self, user_name):
        return self.teams.get(user_name.strip())

    def get_all_teams(self):
        return list(self.teams.values())

    def add_player_to_team(self, user_name, player_id):
        team = self.get_team(user_name)
        if team is None:
            raise ValueError(f"No team found for user '{user_name}'.")

        if team.get_team_size() >= self.MAX_TEAM_SIZE:
            raise ValueError(
                f"Team '{team.team_name}' already has {self.MAX_TEAM_SIZE} players added (maximum reached)."
            )

        clean_id = player_id.strip().upper()
        player = self.catalog.get_player(clean_id)
        if player is None:
            raise ValueError(f"Player ID '{player_id}' does not exist in catalog.")

        team.add_player(player)
        return player

    def remove_player_from_team(self, user_name, player_id):
        team = self.get_team(user_name)
        if team is None:
            raise ValueError(f"No team found for user '{user_name}'.")

        removed = team.remove_player(player_id.strip().upper())
        if not removed:
            raise ValueError(f"Player ID '{player_id}' is not in '{team.team_name}'.")
        return True

    # ----------------------------------------------------------
    # ROUND STATS, SIMULATION & POINTS CALCULATION
    # ----------------------------------------------------------

    def record_player_performance(self, round_name, player_id, stats):
        round_name = round_name.strip()
        clean_id = player_id.strip().upper()

        if not round_name:
            raise ValueError("Round name cannot be empty.")

        if self.catalog.get_player(clean_id) is None:
            raise ValueError(f"Player ID '{player_id}' does not exist in catalog.")

        return self.points_calculator.record_round_player(round_name, clean_id, stats)

    def _generate_random_stats(self, player):
        role = getattr(player, "role", "").lower()

        if "bowler" in role:
            runs = random.choice([0, 2, 5, 10, 15, 22])
            wickets = random.choices([0, 1, 2, 3, 4], weights=[20, 35, 25, 15, 5])[0]
        elif "all-rounder" in role:
            runs = random.randint(5, 75)
            wickets = random.choices([0, 1, 2, 3], weights=[30, 40, 20, 10])[0]
        else:  # Batsman or Wicketkeeper
            runs = random.choices(
                [0, random.randint(1, 29), random.randint(30, 49), random.randint(50, 99), random.randint(100, 130)],
                weights=[10, 40, 25, 20, 5]
            )[0]
            wickets = 0

        fours = min(runs // 4, random.randint(0, max(1, runs // 6)))
        remaining_runs = max(0, runs - fours * 4)
        sixes = min(remaining_runs // 6, random.randint(0, max(1, remaining_runs // 10)))

        catches = random.choices([0, 1, 2], weights=[65, 28, 7])[0]
        stumpings = random.choices([0, 1], weights=[75, 25])[0] if "wicket" in role else 0
        run_outs = random.choices([0, 1], weights=[85, 15])[0]

        return {
            "runs": runs,
            "fours": fours,
            "sixes": sixes,
            "wickets": wickets,
            "catches": catches,
            "stumpings": stumpings,
            "run_outs": run_outs,
            "played": True,
        }

    def simulate_round(self, round_name):
        round_name = round_name.strip()
        if not round_name:
            raise ValueError("Round name cannot be empty.")

        if not self.teams:
            raise ValueError("No fantasy teams registered yet. Register teams and add players first.")

        selected_players = {}
        for team in self.teams.values():
            for player in team.get_players():
                selected_players[player.player_id] = player

        if not selected_players:
            raise ValueError("No players have been selected in any team yet.")

        existing_round = self.points_calculator.round_stats.get(round_name, {})
        for player_id in selected_players:
            if player_id in existing_round:
                raise ValueError(
                    f"Player '{player_id}' already recorded in round '{round_name}'."
                )

        round_results = []
        for player_id, player in selected_players.items():
            stats = self._generate_random_stats(player)
            pts = self.record_player_performance(round_name, player_id, stats)
            round_results.append((player, stats, pts))

        return round_results

    def calculate_team_points(self, team):
        total_points = 0
        for player in team.get_players():
            total_points += self.points_calculator.get_player_total_points(player.player_id)
        return total_points

    def calculate_team_round_points(self, team, round_name):
        round_total = 0
        for player in team.get_players():
            round_total += self.points_calculator.get_player_round_points(
                round_name, player.player_id
            )
        return round_total

    # ----------------------------------------------------------
    # LEADERBOARD GENERATION & DISPLAY
    # ----------------------------------------------------------

    def generate_leaderboard(self):
        standings = []
        for team in self.teams.values():
            points = self.calculate_team_points(team)
            standings.append((team, points))

        standings.sort(key=lambda item: (-item[1], item[0].team_name.lower()))
        return standings

    def generate_round_leaderboard(self, round_name):
        standings = []
        for team in self.teams.values():
            points = self.calculate_team_round_points(team, round_name)
            standings.append((team, points))

        standings.sort(key=lambda item: (-item[1], item[0].team_name.lower()))
        return standings

    def display_leaderboard(self):
        standings = self.generate_leaderboard()

        if not standings:
            print("\nNo fantasy teams registered yet.")
            return

        print("\n========================================================")
        print("                  FANTASY LEAGUE LEADERBOARD            ")
        print("========================================================")
        print(f"{'Rank':<6} {'Team Name':<20} {'Owner':<16} {'Points':>8}")
        print("-" * 56)

        for rank, (team, points) in enumerate(standings, start=1):
            print(f"{rank:<6} {team.team_name:<20} {team.user_name:<16} {points:>8}")

        print("========================================================")

        highest_points = standings[0][1]
        winners = [team.team_name for team, pts in standings if pts == highest_points]

        if len(winners) == 1:
            print(f"Current Leader: {winners[0]} ({highest_points} pts)")
        else:
            print(f"Current Tie: {', '.join(winners)} ({highest_points} pts)")

    def display_round_winners(self):
        rounds = self.points_calculator.get_rounds()
        if not rounds:
            print("\nNo round data available.")
            return

        if not self.teams:
            print("\nNo fantasy teams registered yet.")
            return

        for round_name in rounds:
            standings = self.generate_round_leaderboard(round_name)
            print(f"\n========== {round_name.upper()} TEAM STANDINGS ==========")
            print(f"{'Rank':<6} {'Team Name':<20} {'Owner':<16} {'Points':>8}")
            print("-" * 56)
            for rank, (team, points) in enumerate(standings, start=1):
                print(f"{rank:<6} {team.team_name:<20} {team.user_name:<16} {points:>8}")
            print("-" * 56)

            highest = standings[0][1]
            winners = [team.team_name for team, pts in standings if pts == highest]
            if len(winners) == 1:
                print(f"{round_name} Winner: {winners[0]} ({highest} pts)")
            else:
                print(f"{round_name} Tie: {', '.join(winners)} ({highest} pts)")

    def display_final_winner(self):
        standings = self.generate_leaderboard()
        if not standings:
            return

        self.display_leaderboard()
        highest_points = standings[0][1]
        winners = [team.team_name for team, pts in standings if pts == highest_points]

        print("\n========================================================")
        if len(winners) == 1:
            print(f"  OVERALL LEAGUE WINNER: {winners[0]} ({highest_points} pts)")
        else:
            print(f"  OVERALL LEAGUE TIE: {', '.join(winners)} ({highest_points} pts)")
        print("========================================================")