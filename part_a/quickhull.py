from objects import Point, Polygon
from scipy.spatial import ConvexHull
import numpy as np

def quickhull(points):
    points_array = np.array([(p.x, p.y) for p in points])
    quick_hull = ConvexHull(points=points_array)
    # Convert the hull vertices into a list of Points
    hull_points = [Point(x, y) for x, y in points_array[quick_hull.vertices]]
    # Create a Polygon object from the list of Points
    return Polygon(hull_points)