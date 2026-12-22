import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method

    elements = np.array(a).flatten()
    if (len(elements) != new_shape[0] * new_shape[1]):
        return []

    row, col = new_shape

    reshaped_matrix = [elements[i*col:(i+1)*col] for i in range(row)]
    return reshaped_matrix