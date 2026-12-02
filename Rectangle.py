class Rectangle:

    def __init__(self, length, width):
        if length > 0 and width > 0:
            self.length = length
            self.width = width
        else:
            raise ValueError ("Сторона прямоугольника должна быть положительна")

    def __str__(self):
        return f"Прямоугольник {self.length} x {self.width}"
    

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)

    def scale(self, factor):
        if factor <= 0:
            raise ValueError("Коэффициент должен быть положительным")
        else:
            self.length *= factor
            self.width *= factor
            return self.length, self.width


    
rect = Rectangle(3, 4)
print(rect.area())
print(rect.perimeter())
rect.scale(2)
print(rect)
print(rect.area())