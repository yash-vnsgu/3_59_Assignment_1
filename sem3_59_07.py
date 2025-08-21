# Q7 Given a list slice it into a 3 equal chunks and reverse each list.

def split_and_reverse(lst):
    n = len(lst)
    if n % 3 != 0:
        raise ValueError("List length is not divisible by 3")
    
    k = n // 3
    chunks = [lst[i:i+k][::-1] for i in range(0, n, k)]
    return chunks

data = [1, 2, 3, 4, 5, 6, 7, 8, 9]

result = split_and_reverse(data)
print(result)  
