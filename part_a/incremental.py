from objects import Point, Polygon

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
        

def ccw(p1, p2, p3):
    """Tests whether the turn formed by A, B, and C is ccw"""
    return (p2.x - p1.x) * (p3.y - p1.y) > (p2.y - p1.y) * (p3.x - p1.x) 

def graham_scan(points):
    """Implementation of Graham's Scan algorithm"""
    points = sorted(points, key=lambda point: (point.x, point.y))
    L_upper = [points[0], points[1]]

    for p in points[2:]:
        L_upper.append(p)
        while len(L_upper) > 2 and \
            ccw(L_upper[-3], L_upper[-2], L_upper[-1]):
            tmp = L_upper.pop()
            _ = L_upper.pop()
            L_upper.append(tmp)

    L_lower = [points[-1], points[-2]]

    for p in reversed(points[:-2]):
        L_lower.append(p)
        while len(L_lower) > 2 and \
            ccw(L_lower[-3], L_lower[-2], L_lower[-1]):
            tmp = L_lower.pop()
            _ = L_lower.pop()
            L_lower.append(tmp)

    L_lower.remove(L_lower[0])
    L_lower.remove(L_lower[-1])
    L_upper.extend(L_lower)

    return Polygon(L_upper)

    
def main():
    points = read_points()
    convex_hull = graham_scan(points)
    print(f"Convex Hull: {convex_hull}")

if __name__ == "__main__":
    main()