def calculate_factorial(total,num):
    if num < 0:
        return "Enter a valid number"
    elif num == 0 or num == 1:
        return total
    else:
        total = total * num
        return calculate_factorial(total, num-1)



total = 1
num = 6
results = calculate_factorial(total,num)
print(results)
