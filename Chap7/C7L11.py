# Assignment
# In Fantasy Quest, players can go to a town's local pub. Drinking virtual beer refills their stamina!
# Complete the should_serve_customer function that determines if a bartender should serve drinks to a customer. Use guard clauses to return False if any condition below isn't met, and return True otherwise:
    # The customer's age is 21 or older
    # The bartender is working
    # The time is between 5 and 10 o'clock (inclusive of both 5 and 10)

def should_serve_customer(customer_age, on_break, time):
    # if customer_age < 21 or on_break or time < 5 or time > 10:
    #     return False
    # return True

    if customer_age < 21:
        return False
    if on_break:
        return False
    if time < 5 or time > 10:
        return False
    return True