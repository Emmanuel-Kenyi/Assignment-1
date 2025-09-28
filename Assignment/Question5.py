# Question 5
import math

class Coordinate:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance(self, other):
        return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)

# Demonstration
point1 = Coordinate(3, 4)
point2 = Coordinate(0, 0)

print("Distance:", point1.distance(point2))
