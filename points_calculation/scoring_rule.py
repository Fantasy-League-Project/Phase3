class ScoringRule:
    DEFAULT_POINTS = {
        "run": 1,
        "four": 1,
        "six": 2,
        "wicket": 25,
        "catch": 8,
        "stumping": 12,
        "run_out": 12,
        "fifty": 10,
        "hundred": 20,
        "duck": -5,
    }

    def __init__(self, rules=None):
        self.rules = dict(rules) if rules is not None else dict(self.DEFAULT_POINTS)

    def get_rule(self, event_name):
        return self.rules.get(event_name, 0)

    def update_rule(self, event_name, points):
        self.rules[event_name] = points