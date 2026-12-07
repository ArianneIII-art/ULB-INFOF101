class Point:
    def __init__(self, x:float, y:float):
        self.x = x
        self.y = y

    def display_point(self):
        print(f"({self.x}, {self.y})")

    def distance(self, p: "Point")-> float:
        return ((self.x - p.x)**2   (self.y - p.y)**2)**1/2

    def distance_origine(self)-> float:
        return distance(Point(0,0))
