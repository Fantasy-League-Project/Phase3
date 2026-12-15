from player_catalog.sample_players import sample_players
from player_catalog.player_catalog import PlayerCatalog
from points_calculation.scoring_rule import ScoringRule
from points_calculation.points_calculation import PointsCalculator
from league_engine.league_engine import LeagueEngine


def get_non_negative_int(prompt):
    while True:
        try:
            val = int(input(prompt))
            if val < 0:
                print("Please enter a non-negative number.")
                continue
            return val
        except ValueError:
            print("Invalid input! Enter a whole number.")


def collect_player_stats():
    print("\nEnter Match Statistics:")
    return {
        "runs": get_non_negative_int("Runs scored: "),
        "fours": get_non_negative_int("Fours: "),
        "sixes": get_non_negative_int("Sixes: "),
        "wickets": get_non_negative_int("Wickets taken: "),
        "catches": get_non_negative_int("Catches: "),
        "stumpings": get_non_negative_int("Stumpings: "),
        "run_outs": get_non_negative_int("Run outs: "),
        "played": True,
    }


def handle_team_selection(engine):
    while True:
        print("\n--- TEAM & PLAYER SELECTION ---")
        print("1. Register New Fantasy Team")
        print("2. View Player Catalog")
        print("3. Add Player(s) to Team")
        print("4. Remove Player from Team")
        print("5. View Fantasy Team Roster")
        print("6. Back to Main Menu")

        sub_choice = input("Choose an option (1-6): ").strip()

        if sub_choice == "1":
            user_name = input("Enter User Name: ").strip()
            team_name = input("Enter Team Name: ").strip()
            try:
                team = engine.register_team(team_name, user_name)
                print(f"Team '{team.team_name}' registered for '{team.user_name}'!")
            except ValueError as e:
                print(f"Error: {e}")

        elif sub_choice == "2":
            engine.catalog.display_players()

        elif sub_choice == "3":
            user_name = input("Enter User Name: ").strip()
            team = engine.get_team(user_name)
            if team is None:
                print(f"Error: User '{user_name}' is not registered. Register a team first.")
                continue

            current_count = team.get_team_size()
            max_players = engine.MAX_TEAM_SIZE
            remaining = max_players - current_count

            if remaining <= 0:
                print(
                    f"Team '{team.team_name}' already has {max_players} players added (maximum limit reached)."
                )
                continue

            print(
                f"\nTeam '{team.team_name}' currently has {current_count}/{max_players} players. "
                f"You can add {remaining} more player(s)."
            )
            engine.catalog.display_players()

            raw_ids = input(
                f"Enter up to {remaining} Player ID(s) (comma-separated, e.g. P001, P002): "
            ).strip()

            if not raw_ids:
                print("Error: No Player IDs entered.")
                continue

            player_ids = [pid.strip().upper() for pid in raw_ids.split(",") if pid.strip()]

            for pid in player_ids:
                if team.get_team_size() >= max_players:
                    print(
                        f"Maximum limit of {max_players} players reached! Skipping remaining IDs ({pid} onwards)."
                    )
                    break

                try:
                    player = engine.add_player_to_team(user_name, pid)
                    left = max_players - team.get_team_size()
                    print(
                        f"Added {player.name} ({player.player_id}) to {user_name}'s team! "
                        f"({team.get_team_size()}/{max_players} added, {left} pending)"
                    )
                except ValueError as e:
                    print(f"Skipped '{pid}': {e}")

        elif sub_choice == "4":
            user_name = input("Enter User Name: ").strip()
            player_id = input("Enter Player ID to remove: ").strip()
            try:
                engine.remove_player_from_team(user_name, player_id)
                print(f"Removed Player ID '{player_id.upper()}' from {user_name}'s team.")
            except ValueError as e:
                print(f"Error: {e}")

        elif sub_choice == "5":
            user_name = input("Enter User Name: ").strip()
            team = engine.get_team(user_name)
            if team is None:
                print(f"Error: No team found for '{user_name}'.")
            else:
                team.display_team()

        elif sub_choice == "6":
            break
        else:
            print("Invalid option. Select 1 to 6.")


def handle_round_stats(engine):
    print("\n--- ROUND STATISTICS ENTRY ---")
    print("1. Simulate Match Round (Auto-Random Stats for Selected Players)")
    print("2. Manual Stats Entry")
    print("3. Back to Main Menu")

    mode = input("Choose mode (1-3): ").strip()
    if mode == "3":
        return

    round_name = input("\nEnter Round Name (e.g., Round 1): ").strip()
    if not round_name:
        print("Round name cannot be empty.")
        return

    if mode == "1":
        try:
            results = engine.simulate_round(round_name)
            print(f"\n========== {round_name.upper()} MATCH SIMULATION ==========")
            for player, stats, pts in results:
                print(
                    f"{player.player_id} | {player.name:<16} ({player.role:<13}) -> "
                    f"Runs: {stats['runs']:<3} | Wkts: {stats['wickets']} | "
                    f"Catches: {stats['catches']} | Points: {pts}"
                )
            print("=====================================================")
            engine.display_leaderboard()
        except ValueError as e:
            print(f"Error: {e}")

    elif mode == "2":
        count = get_non_negative_int("How many players played in this round? ")
        if count == 0:
            print("No players entered.")
            return

        engine.catalog.display_players()

        for i in range(count):
            print(f"\n--- Player {i + 1} of {count} ---")
            while True:
                player_id = input("Enter Player ID (or 'skip' to skip): ").strip().upper()
                if player_id == "SKIP":
                    player_id = None
                    break
                if engine.catalog.get_player(player_id) is None:
                    print(f"Error: Player ID '{player_id}' not found in catalog. Try again.")
                    continue
                if player_id in engine.points_calculator.round_stats.get(round_name, {}):
                    print(
                        f"Error: Player '{player_id}' is already recorded in '{round_name}'. Try another."
                    )
                    continue
                break

            if player_id is None:
                continue

            stats = collect_player_stats()
            try:
                pts = engine.record_player_performance(round_name, player_id, stats)
                print(f"Recorded! {player_id} earned {pts} points in {round_name}.")
            except ValueError as e:
                print(f"Error: {e}")
    else:
        print("Invalid mode. Select 1 to 3.")


def main():
    catalog = PlayerCatalog()
    for p in sample_players:
        catalog.add_player(p)

    scoring_rule = ScoringRule()
    calculator = PointsCalculator(scoring_rule)
    engine = LeagueEngine(catalog, scoring_rule, calculator)

    while True:
        print("\n==========================================")
        print("      FANTASY CRICKET LEAGUE SYSTEM       ")
        print("==========================================")
        print("1. Player & Team Selection")
        print("2. Round Statistics Entry")
        print("3. Calculate Points & Display Leaderboard")
        print("4. Display Round-wise Player Points")
        print("5. Display Round-wise Team Winners")
        print("6. Exit")
        print("==========================================")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            handle_team_selection(engine)
        elif choice == "2":
            handle_round_stats(engine)
        elif choice == "3":
            engine.display_leaderboard()
        elif choice == "4":
            calculator.display_round_points()
        elif choice == "5":
            engine.display_round_winners()
        elif choice == "6":
            if engine.teams and calculator.get_rounds():
                engine.display_round_winners()
                engine.display_final_winner()
            print("\nExiting Fantasy Cricket League System. Goodbye!")
            break
        else:
            print("Invalid choice! Please select 1 to 6.")


if __name__ == "__main__":
    main()