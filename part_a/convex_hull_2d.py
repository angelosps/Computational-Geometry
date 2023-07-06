import random
import numpy as np
from objects import Point
import matplotlib.pyplot as plt
from incremental import graham_scan
from gift_wrapping import jarvis
from divide_and_conquer import dnc
from incremental_visual import visualize_incremental
from test_case_gen import generate_digenerate_test_case
from quickhull import quickhull

def read_points(n_points):
    random_points = [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(n_points)]

    points = []
    for x, y in random_points:
        points.append(Point(float(x), float(y)))

    # print("Point-Set:\n")
    # for p in points:
    #     print(f"{p}, ",end='')
    # print()
    return points

def plot_polygon(polygon, point_set, algo_name):
    _, ax = plt.subplots()

    for i in range(len(polygon.vertices)):
        if i != len(polygon.vertices) - 1:
            ax.plot([polygon.vertices[i].x, polygon.vertices[i+1].x], 
                    [polygon.vertices[i].y, polygon.vertices[i+1].y], 
                    'o-', color='darkblue', markersize=5)
        else:
            ax.plot([polygon.vertices[i].x, polygon.vertices[0].x], 
                    [polygon.vertices[i].y, polygon.vertices[0].y], 
                    'o-', color='darkblue', markersize=5)

    for point in point_set:
        ax.plot(point.x, point.y, 'o', color='steelblue', markersize=3)

    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.grid(color='grey', linestyle='-', linewidth=0.25, alpha=0.5)
    ax.set_title(f'{algo_name} convex hull')
    ax.set_aspect('equal', adjustable='datalim')
    plt.show()


def main():
    np.random.seed(230) # Set seed for reproducibility
    points = read_points(80) # Generate random points in generic position
    graham_hull = graham_scan(points)
    jarvis_hull = jarvis(points)
    dnc_hull = dnc(points)
    quick_hull = quickhull(points)

    # visualize_incremental(points)
    plot_polygon(graham_hull, points, "Graham's Scan")
    plot_polygon(jarvis_hull, points, "Jarvis-March")
    plot_polygon(dnc_hull, points, "Divide and Conquer")
    plot_polygon(quick_hull, points, "QuickHull")

    print(f"Graham's Scan Convex Hull: {graham_hull}")
    print(f"Jarvis' Convex Hull: {jarvis_hull}")
    print(f"DnC Convex Hull: {dnc_hull}")
    print(f"QuickHull Convex Hull: {quick_hull}")

    assert graham_hull == jarvis_hull == dnc_hull == quick_hull # Ensure correctness of convex hulls

    # print("========= Testing degenerate cases =========")
    # degenerate_points = generate_digenerate_test_case(50, percentage_on_line=0.2)
    # graham_hull_deg = graham_scan(degenerate_points)
    # jarvis_hull_deg = jarvis(degenerate_points)
    # dnc_hull_deg = dnc(degenerate_points)
    # quick_hull_deg = quickhull(degenerate_points)

    # plot_polygon(graham_hull_deg, degenerate_points, "Graham's Scan")
    # plot_polygon(jarvis_hull_deg, degenerate_points, "Jarvis-March")
    # plot_polygon(dnc_hull_deg, degenerate_points, "Divide and Conquer")
    # plot_polygon(quick_hull_deg, degenerate_points, "QuickHull")


if __name__ == "__main__":
    main()
