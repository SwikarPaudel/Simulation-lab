from __future__ import division
from random import random
from math import pi
import matplotlib.pyplot as plt
import sys


def rain_drop(length_of_field=1):
    """
    Simulate a random rain drop within the square field.
    """
    return [
        (0.5 - random()) * length_of_field,
        (0.5 - random()) * length_of_field
    ]


def is_point_in_circle(point, length_of_field=1):
    """
    Check if a point lies within the inscribed circle.
    """
    return point[0] ** 2 + point[1] ** 2 <= (length_of_field / 2) ** 2


def plot_rain_drops(drops_in_circle, drops_out_of_circle, length_of_field=1, format="png"):
    """
    Plot the raindrops inside and outside the circle.
    """
    plt.figure()
    plt.xlim(-length_of_field / 2, length_of_field / 2)
    plt.ylim(-length_of_field / 2, length_of_field / 2)

    plt.scatter(
        [e[0] for e in drops_in_circle],
        [e[1] for e in drops_in_circle],
        color="blue",
        label="Drops in circle"
    )

    plt.scatter(
        [e[0] for e in drops_out_of_circle],
        [e[1] for e in drops_out_of_circle],
        color="black",
        label="Drops out of circle"
    )

    plt.legend(loc="center")
    total = len(drops_in_circle) + len(drops_out_of_circle)
    pi_est = 4 * len(drops_in_circle) / total

    plt.title(
        f"{total} drops: {len(drops_in_circle)} in circle, "
        f"π ≈ {pi_est:.4f}"
    )
    plt.savefig(f"rain_drops.{format}")
    plt.close()


def plot_pi_estimates(pi_estimate, total_drops):
    """
    Plot π estimates versus number of drops.
    """
    plt.figure()
    plt.scatter(range(1, total_drops + 1), pi_estimate, s=1)
    plt.hlines(pi, 0, total_drops, color="black", linestyle="dashed", label="Actual π")
    plt.xlim(0, total_drops)

    plt.title("π estimate vs number of rain drops")
    plt.xlabel("Number of rain drops")
    plt.ylabel("π")
    plt.legend()
    plt.savefig(f"pi_estimate_{total_drops}_drops.png")
    plt.close()


def rain(number_of_drops, length_of_field=1, plot=True, dynamic=False):
    """
    Simulate raindrops to estimate π.
    """
    number_of_drops_in_circle = 0
    drops_in_circle = []
    drops_out_of_circle = []
    pi_estimate = []

    for k in range(number_of_drops):
        drop = rain_drop(length_of_field)

        if is_point_in_circle(drop, length_of_field):
            drops_in_circle.append(drop)
            number_of_drops_in_circle += 1
        else:
            drops_out_of_circle.append(drop)

        pi_estimate.append(4 * number_of_drops_in_circle / (k + 1))

        if dynamic:
            plot_rain_drops(drops_in_circle, drops_out_of_circle, length_of_field)

    if plot and not dynamic:
        plot_rain_drops(drops_in_circle, drops_out_of_circle, length_of_field)
        plot_pi_estimates(pi_estimate, number_of_drops)

    return number_of_drops_in_circle, number_of_drops


if __name__ == "__main__":
    try:
        if len(sys.argv) > 1:
            number_of_drops = int(sys.argv[1])
        else:
            number_of_drops = int(input("Enter the number of drops : "))

        result = rain(number_of_drops, plot=True, dynamic=False)

        print("----------------------")
        print(f"{number_of_drops} drops")
        print(f"π estimated as: {4 * result[0] / result[1]:.6f}")
        print("----------------------")

    except ValueError:
        print("Invalid input! Please provide an integer.")