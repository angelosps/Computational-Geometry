from objects import *

def distance(p1, p2, p3):
    return abs((p2.y - p1.y) * p3.x - (p2.x - p1.x) * p3.y + p2.x * p1.y - p2.y * p1.x)

def on_left_of_line(line, point):
    return ((line.p2.x - line.p1.x) * (point.y - line.p1.y) - (point.x - line.p1.x) * (line.p2.y - line.p1.y)) > 0

def quickhull(points):
    if len(points) <= 3:
        return Polygon(points)

    # find the leftmost and rightmost points
    l = min(points, key=lambda p: p.x)
    r = max(points, key=lambda p: p.x)

    print(f"LEFT: {l.x, l.y}")
    print(f"RIGHT: {r.x, r.y}")
    # split points into two sets
    left_set = [p for p in points if p != l and p != r and on_left_of_line(Line(l, r), p)]
    right_set = [p for p in points if p != l and p != r and not on_left_of_line(Line(l, r), p)]
    
    print("RIGHT SET")
    for p in left_set:
        print(p.x, p.y)
        
    print("RIGHT SET")
    for p in right_set:
        print(p.x, p.y)
    # recursive convex hull construction
    hull = Polygon([l, *rec_quickhull(left_set, Line(l, r)), r, *rec_quickhull(right_set, Line(r, l)), l])
    return hull

def rec_quickhull(points, line):
    if not points:
        return []

    # Find point with maximum distance from the line
    max_point = max(points, key=lambda p: distance(line.p1, line.p2, p))

    if max_point in [line.p1, line.p2]:
        return []

    # Create two lines with the max_point
    line1 = Line(line.p1, max_point)
    line2 = Line(max_point, line.p2)

    # Filter points to find those to the left of the lines
    left_set_line1 = [p for p in points if p != max_point and on_left_of_line(line1, p)]
    left_set_line2 = [p for p in points if p != max_point and on_left_of_line(line2, p)]

    return [*rec_quickhull(left_set_line1, line1), max_point, *rec_quickhull(left_set_line2, line2)]
