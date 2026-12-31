#!/usr/bin/python3
import random
number = random.randint(-10000, 10000)
d = abs(number) % 10 * (-1 if number < 0 else 1)
print(
    f"Last digit of {number} is {d} and is "
    + ("greater than 5" if d > 5
       else "0" if d == 0
       else "less than 6 and not 0")
)
