class Point:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Point({self.x}, {self.y})"

    def move(self, dx, dy):
        self.x += dx
        self.y += dy

class Line:

    def __init__(self, start, end):
        self.start = start
        self.end = end

    def __str__(self):
        return f"Line({self.start}, {self.end})"

    def length(self):
        return ((self.end.x - self.start.x) ** 2 + (self.end.y - self.start.y) ** 2) ** 0.5

    def move(self, dx, dy):
        self.start.move(dx, dy)
        self.end.move(dx, dy)

start = Point(0, 0)
end = Point(3, 4)
line = Line(start, end)
print(line)
print(line.length())
line.move(1, 1)
print(start)
print(line.length())