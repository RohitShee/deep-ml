import numpy as np

def chance_yes(score):
    return 1/(1+np.exp(-score))
    pass
