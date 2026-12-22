import numpy as np

def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    """
    Transpose a 2D matrix by swapping rows and columns.
    
    Args:
        a: A 2D matrix of shape (m, n)
    
    Returns:
        The transposed matrix of shape (n, m)
    """
    a = np.array(a)
    a_rows, a_cols = a.shape

    transposed = [[0] * a_rows for _ in range(a_cols)] 
    
    for x in range(a_rows):
        for y in range(a_cols):
            transposed[y][x] = a[x][y]


    return transposed