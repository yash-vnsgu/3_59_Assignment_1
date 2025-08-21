# Q14. Write a Python program to display all the prime numbers within a range

def display_primes(start, end):
    for num in range(start, end + 1):
        if num > 1: 
            is_prime = True
            for i in range(2, int(num**0.5) + 1):
                if num % i == 0:
                    is_prime = False
                    break
            if is_prime:
                print(num, end=" ")

display_primes(10, 50)
