# Part 1: Input data and random numbers

import random

# ---------- INPUT SECTION ----------
# Each pair is (time in minutes, probability)
arrival_table = [(1, 0.25), (2, 0.40), (3, 0.20), (4, 0.15)]
able_table = [(2, 0.30), (3, 0.28), (4, 0.25), (5, 0.17)]
baker_table = [(3, 0.35), (4, 0.25), (5, 0.20), (6, 0.20)]
# -----------------------------------

# Check that the probabilities are not negative and their sum is 1
def check_table(table):
    total = 0
    for time, probability in table:
        if probability < 0:
            raise ValueError("Probability cannot be negative")
        total = total + probability
    if round(total, 4) != 1:
        raise ValueError("Probabilities must add up to 1")

# Get a random number from 1 to 100
def get_digits():
    return random.randint(1, 100)

# Change the random digits to a time, using the table
def get_time(digits, table):
    # 00 in the slides means 100
    if digits == 0:
        digits = 100
    cumulative = 0
    for time, probability in table:
        cumulative = cumulative + probability
        # Stop at the first row that covers the digits
        if digits <= round(cumulative * 100):
            return time

# Test: runs only when we open this file alone
if __name__ == "__main__":
    check_table(arrival_table)
    check_table(able_table)
    check_table(baker_table)
    print("Tables are correct")

    print("Arrival, digits 26:", get_time(26, arrival_table))
    print("Able, digits 95:", get_time(95, able_table))
    print("Baker, digits 21:", get_time(21, baker_table))
