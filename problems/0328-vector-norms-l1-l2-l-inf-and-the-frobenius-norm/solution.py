import numpy as np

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
    
    if arr.ndim not in (1, 2):
        raise ValueError(f"Expected a 1D or 2D array, got {arr.ndim}D with shape {arr.shape}")
    if norm_type == "frobenius":
        if arr.ndim != 2:
            raise ValueError(f"Expected a 2D array, got {arr.ndim}D with shape {arr.shape}")
        norm_type = "l2"

    result:float = 0.0
    if norm_type == "l1":
        for el in arr.flat:
            result += abs(float(el))
    elif norm_type == "l2":
        for el in arr.flat:
            result += float(el) * float(el)
        result = np.sqrt(result)
    elif norm_type == "linf":
        for el in arr.flat:
            if abs(el) > result:
                result = abs(float(el))
    return result