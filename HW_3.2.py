"""
Write a function get_numbers_ticket(min, max, quantity)
 that helps generate a set of unique random numbers 
 for a lottery within the given parameters.
"""

import random

def get_ticket_numbers(min_num, max_num, quantity):

    if not all(isinstance(x, int) and not isinstance(x, bool)
               for x in (min_num, max_num, quantity)):
        return []

    if not (1 <= min_num <= max_num <= 1000 and
            1 <= quantity <= (max_num - min_num + 1)):
        return []

    numbers = random.sample(range(min_num, max_num + 1), quantity)

    return sorted(numbers)


lottery_numbers = get_ticket_numbers(1, 49, 6)
print("Your lottery numbers:", lottery_numbers)

print(get_ticket_numbers(10, 5, 3))
print(get_ticket_numbers(1, 36, 5))