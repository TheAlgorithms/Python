
import numpy as np


def invert_matrix(matrix: list[list[float]]) -> list[list[float]]:
    """
    Returns the inverse of a square matrix using NumPy.

    Parameters:
    matrix (list[list[float]]): A square numeric matrix.

    Returns:
    list[list[float]]: The inverse of the matrix.

    Raises:
    ValueError: If the matrix is invalid or not invertible.

    Results are rounded in doctests to account for floating-point
    differences across platforms and BLAS/LAPACK backends.

    >>> [[round(x, 6) for x in row] for row in invert_matrix([[4.0, 7.0], [2.0, 6.0]])]
    [[0.6, -0.7], [-0.2, 0.4]]

    >>> invert_matrix([[1, 0], [0, 1]])
    [[1.0, 0.0], [0.0, 1.0]]

    >>> invert_matrix([[4]])
    [[0.25]]

    >>> invert_matrix([])
    Traceback (most recent call last):
        ...
    ValueError: Matrix cannot be empty

    >>> invert_matrix([[1, 2, 3], [4, 5, 6]])
    Traceback (most recent call last):
        ...
    ValueError: Matrix must be square

    >>> invert_matrix([[1, 2], [3]])
    Traceback (most recent call last):
        ...
    ValueError: Matrix must contain consistent numeric rows

    >>> invert_matrix([[1.0, 2.0], [0.0, 0.0]])
    Traceback (most recent call last):
        ...
    ValueError: Matrix is not invertible

    >>> invert_matrix([[float("inf")]])
    Traceback (most recent call last):
        ...
    ValueError: Matrix must contain finite values

    >>> invert_matrix([["a"]])
    Traceback (most recent call last):
        ...
    ValueError: Matrix must contain consistent numeric rows
    """
    if not matrix:
        raise ValueError("Matrix cannot be empty")

    try:
        np_matrix = np.array(matrix, dtype=float)
    except (ValueError, TypeError) as error:
        raise ValueError(
            "Matrix must contain consistent numeric rows"
        ) from error

    if (
        np_matrix.ndim != 2
        or np_matrix.shape[0] != np_matrix.shape[1]
    ):
        raise ValueError("Matrix must be square")

    if not np.isfinite(np_matrix).all():
        raise ValueError("Matrix must contain finite values")

    try:
        inv_matrix = np.linalg.inv(np_matrix)
    except np.linalg.LinAlgError as error:
        raise ValueError("Matrix is not invertible") from error

    return inv_matrix.tolist()


if __name__ == "__main__":
    import doctest

    doctest.testmod()

    mat = [[4.0, 7.0], [2.0, 6.0]]
    print("Original Matrix:")
    print(mat)
    print("Inverted Matrix:")
    print(invert_matrix(mat))
