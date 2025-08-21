# Q12 Given a list iterate it and display numbers which are divisible by 5 and if you find number greater than 150 stop the loop iteration

def divisible_by_five(lst):
    for num in lst:
        if num > 150:
            break
        if num % 5 == 0:
            print(num)

data = [10, 20, 33, 46, 55, 75, 120, 160, 200]
divisible_by_five(data)
