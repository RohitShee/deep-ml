import torch

def flatten_then_reshape(x: torch.Tensor, new_shape) -> torch.Tensor:
    y = x.flatten()
    z = y.reshape(new_shape)
    return z

def transpose_last_two(x: torch.Tensor) -> torch.Tensor:
    y = x.transpose(-1,-2)
    return y
