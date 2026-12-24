# Assignment
# There is a bug in check_high_score: it always returns the same string, regardless of the inputs! Change the conditional statement to fix the bug.
# If the names match, return the string:
    # You are the highest scoring player!
# Otherwise, return:
    # You are not the highest scoring player!

def check_high_score(current_player_name, high_scoring_player_name):
    if current_player_name == high_scoring_player_name:
        return "You are the highest scoring player!"
    else:
        return "You are not the highest scoring player!"
