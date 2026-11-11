def set_function(numbers):
    new_numbers = []
    for value in numbers:
        if value not in new_numbers:
            new_numbers.append(value)
    return new_numbers



numbers = [1,2,3,4,5,1,2,6]

result = set_function(numbers)
print(result)