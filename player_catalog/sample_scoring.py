
from player_catalog.scoring_rules import ScoringRule

sample_rules = {
    "run": 1,
    "wicket": 25,
    "catch": 8,
}

scoring = ScoringRule(sample_rules)
