from objects import Point, Polygon
from math import sqrt

def read_points():
    points = []
    n = int(input())
    for _ in range(0, n):
        x,y = str(input()).split()
        points.append(Point(float(x), float(y)))

    print(f"Point-Set:\n")
    for i, p in enumerate(points):
        print(f"P{(i+1)}: {p}")
    print()
    return points

CCW = 1
CW = -1
COLLINEAR = 0

def orientation(p1, p2, p3):
    d = (p3.y-p2.y) * (p2.x-p1.x) - (p2.y-p1.y) * (p3.x-p2.x)
    if d > 0: # CCW
        return CCW
    elif d < 0: # CW
        return CW
    else: # Collinear
        return COLLINEAR
    
def is_between(p1, p2, p3):
    def dist():
        return sqrt((p2.y-p1.y)**2 + (p2.x-p1.x)**2)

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
            o = orientation(cur_point, next_point, point)
            if next_point == cur_point or o == CCW or \
                    is_between(cur_point, point, next_point):
                next_point = point
        cur_point = next_point
        if cur_point == ch[0]:
            break
    return Polygon(ch)


def main():
    points = read_points()
    convex_hull = jarvis(points)
    print(f"Convex Hull: {convex_hull}")

if __name__ == "__main__":
    main()