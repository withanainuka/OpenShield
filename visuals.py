import math
import matplotlib.pyplot as plt
from physics import intensity

def heatmap(I0, mu, shield_x, grid_min=-10, grid_max=10, step=0.5):
    xs = []
    ys = []
    intensities = []

    y = grid_min
    while y <= grid_max:
        x = grid_min
        while x <= grid_max:
            r = math.sqrt(x**2 + y**2)
            I = intensity(I0, r, mu, shield_x)

            xs.append(x)
            ys.append(y)
            intensities.append(I)

            x += step
        y += step

    plt.scatter(xs, ys, c=intensities)
    plt.colorbar(label="Intensity")
    plt.title(f"OpenShield Heatmap | mu={mu}, thickness={shield_x}")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.show()