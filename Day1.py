numbers = [10, 25, 5, 40, 15]

largest = numbers[0]

for i in numbers:
    if i > largest:
        largest = i

print("Largest number:", largest)

(or)

numbers = [10, 25, 5, 40, 15]

largest = max(numbers)

print("Largest number:", largest)
