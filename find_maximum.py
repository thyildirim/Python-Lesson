numbers = [12, 45, -3, 89, 23, 7]

maximum = numbers[0]

for i in range(1,len(numbers)):
    if maximum < numbers[i]:
        maximum = numbers[i]

print(maximum)