
numbers = [12, 5, 27, 8, 14]

smallest = numbers[0]
largest = numbers[0]
total = 0

for number in numbers:
    if number < smallest:
        smallest = number

    if number > largest:
        largest = number

    total += number

average = total / len(numbers)

print("Smallest:", smallest)
print("Largest:", largest)
print("Total:", total)
print("Average:", average)
