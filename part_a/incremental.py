from objects import Polygon

def ccw(A, B, C):
    """Tests whether the turn formed by A, B, and C is ccw"""
    return (B.x - A.x) * (C.y - A.y) > (B.y - A.y) * (C.x - A.x) 


def graham_scan(points):
    """Implementation of Graham's Scan algorithm"""
    points = sorted(points, key=lambda point: (point.x, point.y))

    upper_hull = create_hull(points)
    lower_hull = create_hull(reversed(points))
    
    hull_points = upper_hull + lower_hull[1:-1]
    
    return Polygon(hull_points)


def create_hull(points):
    """Helper method to create the upper / lower hull"""
    hull = []
    for p in points:
        hull.append(p)
        while len(hull) > 2 and ccw(hull[-3], hull[-2], hull[-1]):
            hull.pop(-2)
    return hull