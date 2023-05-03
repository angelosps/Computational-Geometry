from objects import Point, Polygon
from incremental import graham_scan
from gift_wrapping import jarvis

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


def main():
    points = read_points()
    
    graham_hull = graham_scan(points)
    print(f"Graham's Scan Convex Hull: {graham_hull}")
    jarvs_hull = jarvis(points)
    print(f"Jarvis' Convex Hull: {jarvs_hull}")
    
    assert graham_hull == jarvs_hull

if __name__ == "__main__":
    main()