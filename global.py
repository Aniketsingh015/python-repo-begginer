def sum(a,b):
    print("Hy I am summing")
    c=a+b
    global z
    z=4
    return c

z=3
print(sum(3,12))
print(z)
