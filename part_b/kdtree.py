import matplotlib.pyplot as plt
import random


def kd_tree(points, depth=0):
    if not points:
        return None

    k = len(points[0])
    axis = depth % k
    points.sort(key=lambda x: x[axis])
    median = len(points) // 2

    return {"point": points[median],
            "left": kd_tree(points[:median], depth + 1),
            "right": kd_tree(points[median + 1:], depth + 1)}

def plot_tree(tree, min_x, max_x, min_y, max_y, prev_node=None, branch=None, depth=0):
    if tree is None:
        return

    cur_node = tree["point"]
    left_branch = tree["left"]
    right_branch = tree["right"]

    # set line's width depending on tree's depth
    color = 'k' if depth > len(colors)-1 else colors[depth]
    linewidth = 0.1 if depth > len(colors)-1 else 0.3

    k = len(cur_node)
    axis = depth % k

    if axis == 0:
        if branch == 'left':
            max_y = prev_node[1]
        elif branch == 'right':
            min_y = prev_node[1]
        plt.plot([cur_node[0], cur_node[0]], [min_y, max_y], color=color, linewidth=linewidth)

    elif axis == 1:
        if branch == 'left':
            max_x = prev_node[0]
        elif branch == 'right':
            min_x = prev_node[0]
        plt.plot([min_x, max_x], [cur_node[1], cur_node[1]], color=color, linewidth=linewidth)

    plt.plot(cur_node[0], cur_node[1], 'ko')
    plot_tree(left_branch, min_x, max_x, min_y, max_y, cur_node, 'left', depth + 1)
    plot_tree(right_branch, min_x, max_x, min_y, max_y, cur_node, 'right', depth + 1)


def range_query(node, range_min, range_max, depth=0):
    """Returns all points within the given range"""
    if node is None:
        return []

    k = len(node["point"])
    axis = depth % k

    results = []
    if range_min <= node["point"] <= range_max:
        results.append(node["point"])

    if node["point"][axis] >= range_min[axis]:
        results.extend(range_query(node["left"], range_min, range_max, depth + 1))

    if node["point"][axis] <= range_max[axis]:
        results.extend(range_query(node["right"], range_min, range_max, depth + 1))

    return results

random.seed(230)
n_points = 60
points = [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(n_points)]
tree = kd_tree(points)

range_min = (0,0)
range_max = (30,20)
query_result = range_query(tree, range_min, range_max, depth=0)

print("Query result")
for (x,y) in query_result:
    print(f"({x:.2f}, {y:.2f})")

colors = ['r', 'b', 'g', 'c', 'm', 'y', 'k']

plt.figure(figsize=(10,10))
plt.axis([0, 100, 0, 100])          # boundaries are defined here to match the range of our points
plt.title("Produced Kd-Tree")
plot_tree(tree, 0, 100, 0, 100)     # boundaries are defined here to match the range of our points
plt.show()