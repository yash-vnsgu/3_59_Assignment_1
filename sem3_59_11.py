# Q11 calculate the sum of all number between 1 and given number

def sum_numbers(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

print(sum_numbers(10))  
