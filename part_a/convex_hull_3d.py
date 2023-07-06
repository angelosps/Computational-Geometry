import numpy as np
from scipy.spatial import ConvexHull
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

def beneath_beyond(points):
    if len(points) < 4:
        raise ValueError("At least four points are required to construct a 3D convex hull.")
    hull = ConvexHull(points)
    return hull

points = np.random.rand(100, 3)  # 100 random points in 3D
hull = beneath_beyond(points)

fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")

ax.scatter(points[:,0], points[:,1], points[:,2])

faces = [hull.points[simplex] for simplex in hull.simplices]

face_colors = plt.cm.viridis(np.linspace(0, 1, len(faces)))
ax.add_collection3d(Poly3DCollection(faces, alpha=.25, linewidths=1, edgecolors='purple', facecolors=face_colors))

for angle in range(0, 360):
    ax.view_init(30, angle)
    plt.draw()
    plt.pause(.001)

ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
plt.show()