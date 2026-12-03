import numpy as np

def accuracy_score(y_true, y_pred):
    return np.mean(1-np.abs(y_true-y_pred))