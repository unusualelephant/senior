


import math
class Circle:
    """This is the Circle class"""

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

c = Circle(10)
print(c.area())

print("The radius is %.2f" % (c.area()))

