class Point:
    """Class representing a Point in 2 dimensions"""
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x:.1f}, {self.y:.1f})"


    def __eq__(self, other):
        return (self.x, self.y) == (other.x, other.y)


    def __hash__(self):
        return hash((self.x, self.y))


class Line:
    def __init__(self, point1, point2):
        self.left_point = point1 if point1.x < point2.x else point2
        self.right_point = point2 if point2.x > point1.x else point1
    
    def is_above(self, point):
        return ((point.x - self.left_point.x) * (self.right_point.y - self.left_point.y)
                > (point.y - self.left_point.y) * (self.right_point.x - self.left_point.x))
    
    def is_below(self, point):
        return ((point.x - self.left_point.x) * (self.right_point.y - self.left_point.y)
                < (point.y - self.left_point.y) * (self.right_point.x - self.left_point.x))


class Polygon:
    """Class representing a Polygon"""
    def __init__(self, *vertices):
        if len(vertices) == 1 and isinstance(vertices[0], list):
            self.vertices = vertices[0]
        else:
            self.vertices = list(vertices)

    def __str__(self):
        vertex_strings = [str(vertex) for vertex in self.vertices]
        return " -> ".join(vertex_strings)


    def __eq__(self, other):
        return set(self.vertices) == set(other.vertices)


    def add_vertex(self, vertex):
        self.vertices.append(vertex)
