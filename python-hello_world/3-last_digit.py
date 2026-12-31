#!/usr/bin/python3
import random
number = random.randint(-10000, 10000)
print(f"Last digit of {number} is {str(number)[-1] if number > 0 else "-"+str(number)[-1]} and is","less than 6" if number < 6 else ("greater than 5" if number > 5 else "0"))
