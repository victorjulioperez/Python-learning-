#!/usr/bin/env python3

number = int(input("Enter the number:\n"))

print (f"\n multiplication tablet for {number}:\n")

for i in range(0, 10):
    print(f"{number} x {i} = {number * i}")