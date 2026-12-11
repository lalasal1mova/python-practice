# =============
# FIRST IMPORT
#==============

# import geometry

# a = float(input("Enter a weight of the rectangle: "))
# b = float(input("Enter a height of the rectangle: "))

# print(f"Area of the rectangle is {geometry.rectangle_area(a, b):.2f}")

# ==============
# SECOND IMPORT
#===============

# from geometry import circle_area

# r = float(input("Enter a radius of the circle: "))

# print(f"Area of the circle is {circle_area(r):.2f}")

# =============
# THIRD IMPORT
#==============

import geometry as g

a = float(input("Enter one side of the triangle: "))
h = float(input("Enter height of the side: "))

print(f"Area of the triangle is {g.triangle_area(a, h):.2f}")