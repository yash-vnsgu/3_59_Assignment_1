# Q5 Given a two list. Create a third list by picking an odd-index element from the first
# list and even index elements from second.

list1 = [1,2,3,4,"hello"]
list2 = ["yash","keyur","jay",30,50]
list3 = []
for i in range(len(list1)):
    if i%2 != 0:
        list3.append(list1[i])
for i in range(len(list2)):
    if i%2 == 0:
        list3.append(list2[i])
print("This is List 3: Element")

print(list3)
