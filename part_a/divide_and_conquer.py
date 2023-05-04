from objects import Polygon, Line, Point

def make_hull(points) -> list:
    if len(points) == 1:
        return points

    mid = len(points) // 2
    left_hull = make_hull(points[:mid])
    right_hull = make_hull(points[mid:])
    return merge_hulls(left_hull, right_hull)

def find_tangent(hull1: list[Point], hull2: list[Point], p: Point, q: Point, upper: bool) -> tuple[Line, tuple[int, int]]:
    raise NotImplementedError


def merge_hulls(hull1: list[Point], hull2: list[Point]) -> list[Point]:
    # Rightmost point of left hull
    p = max(hull1, key=lambda point: point.x)
    # Leftmost point of right hull    
    q = min(hull2, key=lambda point: point.x)
    raise NotImplementedError


def dnc(points) -> Polygon:
    points = sorted(points, key=lambda point: point.x)
    mid = len(points) // 2
    left_hull = make_hull(points[:mid])
    right_hull = make_hull(points[mid:])
    # hull = merge_hulls(left_hull, right_hull)
    # return Polygon(hull)
    raise NotImplementedError
