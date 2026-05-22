#!/usr/bin/env python3

# Define the original list
original_list = [2, 8, 9, 48, 8, 22, -12, 2]

# Create a new list with only values > 5, each increased by 2
new_list = []
for number in original_list:
    if number > 5:
        new_list.append(number + 2)

# Display both lists
print(original_list)
print(new_list)