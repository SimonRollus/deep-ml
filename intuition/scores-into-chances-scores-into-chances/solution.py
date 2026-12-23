import numpy as np
from math import e

def chances(scores):
    # scores: one number per option, any size, can be negative
    # return one chance per option

    scores = np.array(scores)

    total = sum(e ** x for x in scores)
    scores = list(map(lambda x : e**x / total, scores))
    return scores
