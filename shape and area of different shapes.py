class Shape:
    def area(self):
        pass

class Rectangle(Shape):
    def area(self, l, b):
        print("Area =", l * b)

class Circle(Shape):
    def area(self, r):
        print("Area =", 3.14 * r * r)

r = Rectangle()
r.area(5, 4)

c = Circle()
c.area(3)

