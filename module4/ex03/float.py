#!/usr/bin/env python3

num_str = input("Give me a number: ")

# Convert to float first
num = float(num_str)

# Check if it's a whole number
if num.is_integer():
    print("This number is an integer.")
else:
    print("This number is a decimal.")