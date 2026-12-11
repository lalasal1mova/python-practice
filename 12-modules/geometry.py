from math import pi

def circle_area(r):
    return pi * r * r

def rectangle_area(a, b):
    return a * b

def triangle_area(a, h):
    return (a * h) / 2

if __name__ == "__main__":
    print(circle_area(5))
    print(rectangle_area(4, 6))
    print(triangle_area(3, 8))