def check_even_or_odd(numbers):
    for i in numbers:
        if i % 2 == 0:
            print("Even")
        else:
            print("Odd")

numbers = [12,5,4,-1]


check_even_or_odd(numbers)