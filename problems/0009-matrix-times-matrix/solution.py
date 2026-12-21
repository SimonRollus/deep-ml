import numpy as np

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:

    a = np.array(a)
    b = np.array(b)

    a_rows, a_cols = a.shape
    b_rows, b_cols = b.shape

    if (a_cols != b_rows):
        return -1

    c = [[0] * b_cols for _ in range(a_rows)]

    b_transposed = np.transpose(b)

    for i in range(a_rows):
        for j in range(b_cols):
            c[i][j] = dot(a[i], b_transposed[j])
    
    return c