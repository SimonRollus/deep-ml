import numpy as np
import functools as ft

def multiply(row):
    return ft.reduce(lambda result, current : result * current, np.array(row).flatten())

def effect(paths):
    # paths: every route from the input to the output,
    #        each a list of its stages' rates, in order
    # return how much the output moves per 1 unit of nudge at the input
    print(paths)
    return sum(multiply(row) for row in paths)
