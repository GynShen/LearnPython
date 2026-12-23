# Assignment
# Complete the take_magic_damage function. It should return the player's remaining health after a spell hits them. It takes four parameters:
    # health: The player's starting health
    # resist: The amount of damage the player's magic resistance blocks
    # amp: The attacker's magic damage multiplier
    # spell_power: The spell's base damage

    # Multiply spell_power by amp to get the spell's full damage.
    # Subtract resist from the full damage to get the damage the player takes.
    # Subtract that damage from health and return the player's remaining health.

def take_magic_damage(health, resist, amp, spell_power):
    full_damage = spell_power * amp
    damage_taken = full_damage - resist
    return health - damage_taken
