import numpy as np

def rescale(known, listings):
    minimum = np.min(known, axis=0)
    maximum = np.max(known, axis=0)

    scale = maximum - minimum

    # Prevent division by zero for constant columns
    scale = np.where(scale == 0, 1, scale)

    known = (known - minimum) / scale
    listings = (listings - minimum) / scale

    return known, listings