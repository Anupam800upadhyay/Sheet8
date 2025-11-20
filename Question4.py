def power(A, B):
    result = 1
    for _ in range(B):
        result *= A
    return result
print(power(2, 3))  
 