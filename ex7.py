from enum import unique
from multiprocessing.reduction import duplicate

numbers = [10,2,2,4,5]
max = numbers[0]
duplicate_numbers = numbers[0]

for number in numbers:
    if number > max:
        max = number
print(max)

print(numbers[1:-1])
numbers.sort()
numbers.reverse()

print(numbers)

numbers2 = [10,2,2,4,4,4,4,5]
uniques = []
for number in numbers2:
    if number not in uniques:
        uniques.append(number)
print(uniques)