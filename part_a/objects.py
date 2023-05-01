class Point:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x:.1f}, {self.y:.1f})"

class Polygon:
    def __init__(self, *vertices):
        if len(vertices) == 1 and isinstance(vertices[0], list):
            self.vertices = vertices[0]
        else:
            self.vertices = list(vertices)

    def __str__(self):
        vertex_strings = [str(vertex) for vertex in self.vertices]
        return " -> ".join(vertex_strings)

    def add_vertex(self, vertex):
        self.vertices.append(vertex)
