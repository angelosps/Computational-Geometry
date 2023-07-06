import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from objects import Polygon
import numpy as np
from objects import Polygon

def ccw(p1, p2, p3):
    """Tests whether the turn formed by A, B, and C is ccw"""
    return (p2.x - p1.x) * (p3.y - p1.y) > (p2.y - p1.y) * (p3.x - p1.x)


def create_hull(points):
    """Helper method to create the upper / lower hull"""
    hull = points[:2]
    states = [hull[:]]
    for p in points[2:]:
        hull.append(p)
        while len(hull) > 2 and not ccw(hull[-3], hull[-2], hull[-1]):
            hull.pop(-2)
        states.append(hull[:])
    return hull, states

def graham_scan(points):
    """Implementation of Graham's Scan algorithm"""
    points = sorted(points, key=lambda point: (point.x, point.y))
    upper_hull, upper_states = create_hull(points)
    lower_hull, lower_states = create_hull(points[::-1])
    hull_points = upper_hull + lower_hull[1:-1]
    return Polygon(hull_points), upper_states, lower_states

def animate_graham_scan(points, upper_states, lower_states):
    fig, ax = plt.subplots()

    # Convert points to numpy arrays for plotting
    points_np = np.array([(p.x, p.y) for p in points])

    # Animation update function
    def update(num):
        ax.clear()
        # ax.set_title('Step: {}'.format(num))
        ax.plot(points_np[:, 0], points_np[:, 1], 'o')
        if num < len(upper_states):
            hull_points = np.array([(p.x, p.y) for p in upper_states[num]])
            ax.plot(hull_points[:, 0], hull_points[:, 1], 'r-')
        if num < len(lower_states):
            hull_points = np.array([(p.x, p.y) for p in lower_states[num]])
            ax.plot(hull_points[:, 0], hull_points[:, 1], 'r-')
        plt.gca().set_aspect('equal', adjustable='box')

    anim = FuncAnimation(fig, update, frames=max(len(upper_states), len(lower_states)), interval=100, repeat=False)
    # anim.save('./incremental.gif', writer='imagemagick', fps=60)

    plt.show()

def visualize_incremental(points):
    _, upper_states, lower_states = graham_scan(points)
    animate_graham_scan(points, upper_states, lower_states)