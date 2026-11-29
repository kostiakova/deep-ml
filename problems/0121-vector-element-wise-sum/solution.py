from tinygrad.tensor import Tensor

def vector_sum(a: Tensor, b: Tensor) -> Tensor | int:
    # Return the element-wise sum of vectors 'a' and 'b'.
    # If vectors have different shapes, return -1.
    if a.shape[0] != b.shape[0]:
        return -1
    return a+b