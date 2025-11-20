def vOs(radius):
    pi = 3.14159
    volume = 0
    for i in range(radius):
        volume += (4 * pi * radius * radius) / 3
    return volume

print(vOs(2))  
 