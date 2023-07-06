import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import Voronoi, voronoi_plot_2d, Delaunay

np.random.seed(230)
points = np.random.rand(50, 2)

# Compute Voronoi tesselation
voronoi = Voronoi(points)
delaunay_triang = Delaunay(points)

fig, ax = plt.subplots()

# Plot Voronoi diagram
voronoi_plot_2d(voronoi, ax=ax, show_vertices=False, line_colors='red', line_width=2, line_alpha=0.6, point_size=2)
# Plot Delaunay triangulation
ax.triplot(points[:, 0], points[:, 1], delaunay_triang.simplices.copy(), 'bo-', linewidth=1, markersize=5)

plt.show()