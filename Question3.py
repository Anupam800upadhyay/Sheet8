def area(r):
    pi=3.14
    area=0
    for i in range(r):
        area+=pi*r
    return area
r=int(input())
print(area(r))