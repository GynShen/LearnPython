# Complete combat_evaluation with an if/elif/else block that compares player_power and enemy_defense using the rules above. The three result variables start as False.
    # Set only the matching variable (advantage, disadvantage, or evenly_matched) to True.
    # Leave the existing return at the bottom to return all three values. Don't return anywhere else.

def combat_evaluation(player_power, enemy_defense):
    advantage, disadvantage, evenly_matched = False, False, False
    
    # your code here
    if player_power > enemy_defense:
        advantage = True
    elif player_power < enemy_defense:
        disadvantage = True
    else:
        evenly_matched = True

    return advantage, disadvantage, evenly_matched
