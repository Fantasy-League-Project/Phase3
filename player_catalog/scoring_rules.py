
class ScoringRule:

    def __init__(self, rules):
        self.rules = rules

    # Retrieve points for a particular category
    def get_rule(self, category):
        return self.rules.get(category, 0)

    # Display all scoring rules
    def display_rules(self):
        print("\n========== FANTASY SCORING RULES ==========")

        for category, points in self.rules.items():
            print(f"{category}: {points} points")

    # Update scoring rules
    def update_rule(self, category, points):
        self.rules[category] = points

    # Return all scoring rules
    def get_all_rules(self):
        return self.rules.copy()
