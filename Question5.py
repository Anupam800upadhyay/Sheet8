def cube_it(A):
    result = 0
    for _ in range(A):
        result += A * A
    return result
print(cube_it(2))  
print(cube_it(4))  