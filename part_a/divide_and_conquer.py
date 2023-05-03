from objects import Polygon, Line

def make_hull(points) -> list:
    if len(points) <= 3:
        return points
    
    mid = len(points) // 2
    left_hull = make_hull(points[:mid])
    right_hull = make_hull(points[mid:])
    return merge_hulls(left_hull, right_hull)

def find_tangents(hull1, hull2) -> tuple(Line, Line):
    # Find the rightmost point in hull1 and the leftmost point in hull2
    rightmost_point = max(hull1, key=lambda p: p.x)
    leftmost_point = min(hull2, key=lambda p: p.x)
    raise NotImplementedError

def merge_hulls(hull1, hull2) -> list:
    # Find the upper and lower tangent lines between the two hulls
    # upper_tangent, lower_tangent = find_tangents(hull1, hull2)
    raise NotImplementedError

def dnc(points) -> Polygon:
    points = sorted(points, key=lambda point: (point.x, point.y))
    mid = len(points) // 2
    left_hull = make_hull(points[:mid])
    right_hull = make_hull(points[mid:])
    hull = merge_hulls(left_hull, right_hull)
    return Polygon(hull)
