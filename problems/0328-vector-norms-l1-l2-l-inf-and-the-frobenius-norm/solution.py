import numpy as np
import math

def frobenius_norm(arr):
    
    return math.sqrt(sum(abs(a)**2 for a in arr))

def compute_norm(arr: np.ndarray, norm_type: str) -> float:
    """
    Compute the specified norm of the input array.

    'l1', 'l2' and 'linf' are entrywise norms and accept a 1D or 2D array.
    'frobenius' is a matrix norm and must raise a ValueError if arr is not 2D.

    Args:
        arr: Input numpy array (1D or 2D)
        norm_type: Type of norm ('l1', 'l2', 'linf', or 'frobenius')

    Returns:
        The computed norm as a float
    """
   
    arr2 = arr.flatten()

    if norm_type == "l1":
        return sum(abs(x) for x in arr2)
    elif norm_type == "l2":
        return math.sqrt(sum(x**2 for x in arr2))
    elif norm_type == "linf":
        return max(map(abs, arr2))
    elif norm_type == "frobenius" and arr.ndim != 1 :
        return frobenius_norm(arr2)
    else:
        raise ValueError()

    
    
