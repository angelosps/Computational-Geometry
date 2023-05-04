from objects import Polygon, Line, Point
from gift_wrapping import orientation, CW, CCW


def make_hull(points) -> list:
    """Recursive method for DnC algorithm"""
    if len(points) == 1:
        return points

    mid = len(points) // 2

    left_hull = make_hull(points[:mid])
    right_hull = make_hull(points[mid:])
    merged = merge_hulls(left_hull, right_hull)
    # Ensure the merged hull is in CCW order
    if len(merged) > 2:
        if orientation(merged[-1], merged[0], merged[1]) != CCW:
            merged.reverse()

    return merged


def next_point(hull: list[Point], cur_point: Point, ccw: bool) -> Point:
    """Get the next point in given order"""
    cur_point_index = hull.index(cur_point)
    if ccw:
        next_point_idx = (cur_point_index + 1) % len(hull)
    else:
        next_point_idx = cur_point_index - 1

    return hull[next_point_idx]


def make_tangent(
    hull1: list[Point], hull2: list[Point], left: Point, right: Point, upper: bool
) -> Line:
    """Helper function to find upper/lower tangents"""
    while True:
        updated = False
        if upper:
            while orientation(left, right, next_point(hull1, left, ccw=True)) == CCW:
                left = next_point(hull1, left, ccw=True)
                updated = True

            while orientation(left, right, next_point(hull2, right, ccw=False)) == CCW:
                right = next_point(hull2, right, ccw=False)
                updated = True
        else:
            while orientation(left, right, next_point(hull1, left, ccw=False)) == CW:
                left = next_point(hull1, left, ccw=False)
                updated = True

            while orientation(left, right, next_point(hull2, right, ccw=True)) == CW:
                right = next_point(hull2, right, ccw=True)
                updated = True

        if not updated:
            break

    return Line(left, right)


def merge_hulls(hull1: list[Point], hull2: list[Point]) -> list[Point]:
    """Helper function to merge left and right hulls"""
    if len(hull1) == 1 or len(hull2) == 1:
        return hull1 + hull2

    if len(hull1) == 2 and len(hull2) == 2:
        hull1 = sorted(hull1, key=lambda point: point.y, reverse=True)
        hull2 = sorted(hull2, key=lambda point: point.y)
        return hull1 + hull2

    hull1_most_right = max(hull1, key=lambda point: point.x)
    hull2_most_left = min(hull2, key=lambda point: point.x)

    upper_tangent = make_tangent(
        hull1, hull2, hull1_most_right, hull2_most_left, upper=True
    )

    lower_tangent = make_tangent(
        hull1, hull2, hull1_most_right, hull2_most_left, upper=False
    )

    # Add points from hull1
    merged_hull = []
    add_points = False
    for i in range(len(hull1) * 2):
        point = hull1[i % len(hull1)]
        if point == upper_tangent.p1:
            add_points = True
        if add_points:
            merged_hull.append(point)
        if add_points and point == lower_tangent.p1:
            break

    # Add points from hull2
    add_points = False
    for i in range(len(hull2) * 2):
        point = hull2[i % len(hull2)]
        if point == lower_tangent.p2:
            add_points = True
        if add_points:
            merged_hull.append(point)
        if add_points and point == upper_tangent.p2:
            break

    return merged_hull


def dnc(points: list[Point]) -> Polygon:
    """The Divide and Conquer algorithm for Convex Hull"""
    points = sorted(points, key=lambda point: point.x)
    hull = make_hull(points)
    return Polygon(hull)
