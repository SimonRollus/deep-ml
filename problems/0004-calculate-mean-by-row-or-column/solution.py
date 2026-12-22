import numpy as np

def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    if (mode == "column"):
        matrix = np.array(matrix).transpose()
    means = list(map(lambda row: sum(x for x in row)/len(row), matrix))
    return means