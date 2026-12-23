import math, numpy as np

def encode(color, all_colors):
    # color: one of all_colors, e.g. "green"
    # all_colors: every color there is, e.g. ["red", "green", "blue"]
    # return a list of numbers for this color
    size = np.array(all_colors).size
    encoded = [0 for _ in range(size)]
    encoded[all_colors.index(color)] = 1
    return encoded
