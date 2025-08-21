# Q8 Given a list iterate it and count the occurrence of each element and create a
#dictionary to show the count of each element.

from collections import Counter

data = [1, 2, 2, 3, 4, 3, 2, 1]
result = Counter(data)
print(dict(result))  
