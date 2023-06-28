from objects import Point
from incremental import graham_scan
from gift_wrapping import jarvis
from divide_and_conquer import dnc
from quickhull import quickhull

def read_points():
    points = []
    n_points = int(input())
    for _ in range(0, n_points):
        x, y = str(input()).split()
        points.append(Point(float(x), float(y)))

    print("Point-Set:\n")
    for i, p in enumerate(points):
        print(f"P{(i+1)}: {p}")
    print()
    return points


def main():
    """Main program for testing the algorithms"""
    points = read_points()

    graham_hull = graham_scan(points)
    print(f"Graham's Scan Convex Hull: {graham_hull}")
    jarvis_hull = jarvis(points)
    print(f"Jarvis' Convex Hull: {jarvis_hull}")
    assert graham_hull == jarvis_hull
    dnc_hull = dnc(points)
    print(f"DnC Convex Hull: {dnc_hull}")
    assert graham_hull == dnc_hull
    quick_hull = quickhull(points)
    print(f"Quick Hull: {quick_hull}")
    quick_hull.plot_polygon()
    assert quick_hull == dnc_hull

if __name__ == "__main__":
    main()
