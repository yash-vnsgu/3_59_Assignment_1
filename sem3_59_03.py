# Q3 Given a string, display only those characters which are present at an even index
# number.

name = "yash"
for i in range(0,len(name)):
    if i%2 == 0:
        print(name[i])
