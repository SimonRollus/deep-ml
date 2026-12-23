import numpy as np
import math

def batch_iterator(X, y=None, batch_size=64):
    size = len(X)
    n_batch = math.ceil(len(X)/batch_size)
    return [X[i*batch_size:(i+1)*batch_size] for i in range(n_batch)] if y is None else [[X[i*batch_size:(i+1)*batch_size], y[i*batch_size:(i+1)*batch_size]] for i in range(n_batch)]