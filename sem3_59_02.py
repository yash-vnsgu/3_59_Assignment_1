# Q2 Given a range of first 10 numbers, Iterate from start number to the end number
# and print the sum of the current number and previous number

start = 0
end = 10
pervious = 0

print("Current Number + Previous Number = Sum")
for current_num in range(start,end) :
    total = current_num + pervious
    print(current_num ," + ", pervious , " = ", total)
    pervious = current_num
