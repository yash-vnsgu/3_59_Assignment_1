# Q6 Given an input list removes the element at index 4 and add it to the 2nd position
# and also, at the end of the list

my_list = [1,2,"yash","jay",30,40]
delnum = my_list.pop(4)

my_list.insert(1,delnum)
my_list.append(delnum)

print("New List is : " , my_list)
