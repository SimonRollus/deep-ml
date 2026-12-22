import numpy as np

def make_diagonal(x):
    col = x.size
    matrix = [[0]*col for _ in range(col)]
    for i in range(col):
        matrix[i][i] = x[i]
    return matrix