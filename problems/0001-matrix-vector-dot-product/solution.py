def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    a_cols = len(a[0])
    a_rows = len(a)
    b_rows = len(b)

    if (a_cols != b_rows):
        return -1

    scores = [0] * a_rows



    for i in range(a_rows):
        scores[i] = sum(a * b for a, b in zip(a[i], b))

    return scores

    