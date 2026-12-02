
"""
I'm going to count each number every time it shows up
"""
import operator

with open ("nums.txt") as f:
    lines = f.readlines()

numbers = [int(x.strip()) for x in lines]

dictionary = {}

top_3 = []

for number in numbers:
    if number in dictionary:
        dictionary[number] += 1
    if number not in dictionary:
        dictionary[number] = 1

top_3 = sorted(dictionary.items(), key=operator.itemgetter(1), reverse=False)[:3]

i1 = top_3[0][0]
i2 = top_3[1][0]
i3 = top_3[2][0]

print(i1*i2*i3)
