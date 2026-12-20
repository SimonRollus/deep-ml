from math import sqrt

def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    return sqrt(sum(pow(b[i] - a[i], 2) for i in range(len(a))))
