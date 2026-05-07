import math


"""
Class to calculate area of any shape
"""

class Shape:
    def area(self) -> float:
        raise NotImplementedError
    
class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def area(self) -> float:
        return math.pi * self.radius ** 2
    
class Rectangle(Shape):
    def __init__(self, length: float, width: float):
        self.length = length
        self.width = width
    
    def area(self) -> float:
        return self.length * self.width

rectangle = Rectangle(length = 3, width = 4)

print(rectangle.area())