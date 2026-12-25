# 📐 Computational Geometry

Assignments for the **Computational Geometry** course, at Department of Informatics & Telecoms., NKUA (Spring 2022–23).

## Part A — Convex Hull

Four convex hull algorithms in the plane, plus a 3D hull.

| Algorithm | File | Complexity |
|---|---|---|
| Graham's Scan (incremental) | [`part_a/incremental.py`](part_a/incremental.py) | `O(n log n)` |
| Jarvis March (gift wrapping) | [`part_a/gift_wrapping.py`](part_a/gift_wrapping.py) | `O(nh)`, worst case `O(n²)` |
| Divide and Conquer\* | [`part_a/divide_and_conquer.py`](part_a/divide_and_conquer.py) | `O(n log n)` |
| QuickHull | [`part_a/quickhull.py`](part_a/quickhull.py) | `O(n log n)` avg, `O(n²)` worst |
| 3D hull | [`part_a/convex_hull_3d.py`](part_a/convex_hull_3d.py) | — |

Graham's Scan, Jarvis March and Divide and Conquer are implemented from scratch on top of the
`Point` / `Line` / `Polygon` classes in [`part_a/objects.py`](part_a/objects.py). QuickHull and the 3D hull are based on `ConvexHull` from SciPy.

\**the merge step of Divide and Conquer can return a wrong polygon on multiple collinear points. A separate base-case bug, was fixed after submission — original submission is at [`dc93e71`](https://github.com/angelosps/Computational-Geometry/commit/dc93e71737b872748998b782db6e151430d4d83a).*

[`part_a/test_case_gen.py`](part_a/test_case_gen.py) generates degenerate point sets, placing a user-specified fraction of the points on the line `y = 2x` and scattering the rest uniformly in `[0,1]²`.

<p align="center">
  <img src="part_a/incremental.gif" width="420" alt="Graham's Scan step by step">
  <img src="part_a/3D_convex_hull.png" width="380" alt="3D convex hull via SciPy">
</p>

### Run

```bash
cd part_a
python convex_hull_2d.py   # runs all four 2D algorithms on 80 random points, plots and cross-checks them
python convex_hull_3d.py   # 3D hull of 100 random points, rotating view
```

`convex_hull_2d.py` asserts that the four hulls agree. Uncomment the blocks at the end of its `main()` to run the degenerate-case comparison, or `visualize_incremental(points)` for the step-by-step Graham's Scan animation.

---

## Part B — Orthogonal Range Search & Triangulations

### Kd-Tree — [`part_b/kdtree.py`](part_b/kdtree.py)

Implementation of a 2D kd-tree by recursively splitting on the median along alternating axes, with an orthogonal range query and a plot of the induced space partition.

- **Construction:** `O(n log n)` (`O(n)` if the points are already sorted)
- **Range query:** `O(√n + k)`, where `k` is the number of reported points

<p align="center">
  <img src="part_b/kdtree.png" width="480" alt="Kd-tree partition of 60 random points">
</p>

### Voronoi & Delaunay — [`part_b/triangulations.py`](part_b/triangulations.py)

Voronoi diagram and Delaunay triangulation of the same point set.

- **Construction:** `O(n log n)` — Fortune's sweep line for Voronoi, edge flipping for Delaunay
- **Storage:** `O(n)` vertices and edges
- **Point location:** `O(log n)` with a suitable search structure, `O(n)` worst case

<p align="center">
  <img src="part_b/triangulations.png" width="480" alt="Delaunay triangulation overlaid on the Voronoi diagram">
</p>

### Run

```bash
cd part_b
python kdtree.py           # builds a kd-tree over 60 random points, queries [(0,0), (30,20)]
python triangulations.py   # Voronoi diagram + Delaunay triangulation of 50 random points
```

---

## Requirements

```bash
pip install numpy scipy matplotlib
```
