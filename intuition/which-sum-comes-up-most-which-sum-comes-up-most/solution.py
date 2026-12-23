import numpy as np

def chance_of_total(total, sides_a, sides_b):
    # total: the sum the two dice should add up to
    # sides_a, sides_b: how many faces each die has (6 for an ordinary die), numbered from 1
    # return the chance that one roll of the two dice adds up to total
    r_a = [i for i in range(1, sides_a+1)]
    r_b = [i for i in range(1, sides_b+1)]
    r_a_b = [a + b for a in r_a for b in r_b]
    print(r_a_b)
    n_element = len(r_a_b)
    n_success = len(list(filter(lambda x : x == total, r_a_b)))
    print("--------------")
    return n_success/n_element
