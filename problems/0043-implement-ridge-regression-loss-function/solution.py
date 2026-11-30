import numpy as np

def ridge_loss(X: np.ndarray, w: np.ndarray, y_true: np.ndarray, alpha: float) -> float:
    loss = np.mean((y-X@w)**2)
    ridge = alpha * np.sum(w**2)
    return loss+ridge
    pass
