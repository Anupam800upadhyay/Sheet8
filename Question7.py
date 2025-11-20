def area_of_ellipse(a, b):
    pi = 3.14159
    area = 0
    for _ in range(b):
        area += pi * a
    return area
print(area_of_ellipse(4, 3))  
print(area_of_ellipse(5, 2))  