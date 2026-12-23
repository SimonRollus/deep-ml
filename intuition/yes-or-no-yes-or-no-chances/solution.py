import numpy as np
from math import e

def chance_yes(score):
    # score: one number, positive leans yes, negative leans no
    # return the chance of yes
    return 1/(1+e**(-score))

