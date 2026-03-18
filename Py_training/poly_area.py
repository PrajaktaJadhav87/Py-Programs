import math

class Shapes:
    def square(self, side):
        print("Area of Square:", side ** 2)

    def rectangle(self, length, breadth):
        print("Area of Rectangle:", length * breadth)

    def circle(self, radius):
        print("Area of Circle:", round(math.pi * radius ** 2, 2))


obj = Shapes()
obj.square(5)
obj.rectangle(2, 5)
obj.circle(7)