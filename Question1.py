def sqr(n):
    if n<0:
        return -1
    for i in range(n+1):
        if i*i==n:
            return 1
        elif i*i>n:
            break
    return -1
n=int(input())
print(sqr(n))
