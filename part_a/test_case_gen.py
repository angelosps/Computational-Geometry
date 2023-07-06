import random
import numpy as np
from objects import Point

def generate_digenerate_test_case(n, percentage_on_line=0.2):
    # Number of points on the line
    n_line = int(n * percentage_on_line)
    # Generate points on the line y = 2x
    line_points = [Point(i, 2*i) for i in np.linspace(0, 1, n_line)]
    # Generate the remaining points randomly
    random_points = [Point(random.random(), random.random()) for _ in range(n - n_line)]
    return line_points + random_points