from objects import Polygon
from math import sqrt

CCW = 1
CW = -1
COLLINEAR = 0


def orientation(p1, p2, p3):
    d = (p3.y - p2.y) * (p2.x - p1.x) - (p2.y - p1.y) * (p3.x - p2.x)
    if d > 0:  # CCW
        return CCW
    elif d < 0:  # CW
        return CW
    else:  # Collinear
        return COLLINEAR


def is_between(p1, p2, p3):
    def dist(p1, p2):
        return sqrt((p2.y - p1.y) ** 2 + (p2.x - p1.x) ** 2)

    # Check if b is collinear with a and c
    if orientation(p1, p2, p3) != COLLINEAR:
        return False

    # Check if b is between a and c
    return dist(p1, p2) > dist(p1, p3)


def jarvis(points):
    cur_point = min(points, key=lambda point: (point.x, point.y))
    ch = []
    while True:
        ch.append(cur_point)
        next_point = points[0]
        for point in points:
            if point == cur_point:
                continue

            o = orientation(cur_point, next_point, point)
            if (
                cur_point == next_point
                or o == CCW
                or (o == COLLINEAR and is_between(cur_point, next_point, point))
            ):
                next_point = point

        cur_point = next_point
        if cur_point == ch[0]:
            break
    return Polygon(ch)
