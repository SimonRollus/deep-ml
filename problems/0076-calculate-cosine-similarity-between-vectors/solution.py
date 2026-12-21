import numpy as np
import math


def norm(v):
    v = list(map(lambda x : x ** 2, v))
    return math.sqrt(sum(e for e in v))

def dot_product(v1, v2):
    return sum(a*b for a, b in zip(v1, v2))

def cosine_similarity(v1, v2):
    """
    Calculate the cosine_similarity of two vectors.
    Args:
        vec1 (numpy.ndarray): 1D array representing the first vector.
        vec2 (numpy.ndarray): 1D array representing the second vector.
    Returns:
        The cosine_similarity of the two vectors.
    """
    # Implement your code here
    n_v1 = norm(v1)
    n_v2 = norm(v2)

    dot_prod = dot_product(v1, v2)

    return dot_prod / (n_v1 * n_v2)