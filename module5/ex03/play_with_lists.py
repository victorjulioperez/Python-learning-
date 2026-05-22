#!/usr/bin/env python3

original_list = [2, 8, 9, 48, 8, 22, -12, 2]

seen = set()
new_list = []

for number in original_list:
    if number > 5:
        value = number + 2
        if value not in seen:
            seen.add(value)
            new_list.append(value)

print(original_list)
print(new_list)