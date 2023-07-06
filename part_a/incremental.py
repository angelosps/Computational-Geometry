from objects import Polygon


def ccw(p1, p2, p3):
    """Tests whether the turn formed by A, B, and C is ccw"""
    return (p2.x - p1.x) * (p3.y - p1.y) > (p2.y - p1.y) * (p3.x - p1.x)


def graham_scan(points):
    """Implementation of Graham's Scan algorithm"""
    points = sorted(points, key=lambda point: (point.x, point.y))

    upper_hull = create_hull(points)
    lower_hull = create_hull(points[::-1])

    hull_points = upper_hull + lower_hull[1:-1]

    return Polygon(hull_points)


def create_hull(points):
    """Helper method to create the upper / lower hull"""
    hull = points[:2]
    for p in points[2:]:
        hull.append(p)
        while len(hull) > 2 and not ccw(hull[-3], hull[-2], hull[-1]):
            hull.pop(-2)
    return hull