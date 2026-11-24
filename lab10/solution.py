import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    """Create a table filled with consecutive integers starting at zero."""
    return np.arange(rows * columns).reshape(rows, columns).tolist()


def rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
) -> list[list[float]]:
    """Return a rectangular slice of a matrix."""
    array = np.asarray(matrix)
    return array[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
    value: float,
) -> list[list[float]]:
    """Replace a rectangular slice in a copy of the matrix."""
    array = np.asarray(matrix).copy()
    array[row_start:row_stop, column_start:column_stop] = value
    return array.tolist()


def matrix_vector_product(
    matrix: list[list[float]],
    vector: list[float],
) -> list[float]:
    """Multiply a matrix by a vector."""
    return (np.asarray(matrix) @ np.asarray(vector)).tolist()


def matrix_multiply(
    left: list[list[float]],
    right: list[list[float]],
) -> list[list[float]]:
    """Return the matrix product left @ right."""
    return (np.asarray(left) @ np.asarray(right)).tolist()


def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    """Return the transpose of a matrix."""
    return np.asarray(matrix).T.tolist()


def solve_system(
    matrix: list[list[float]],
    vector: list[float],
) -> list[float]:
    """Solve matrix @ x = vector and round the result to six decimals."""
    solution = np.linalg.solve(np.asarray(matrix), np.asarray(vector))
    return np.round(solution, 6).tolist()


def tensor_channel_mean(tensor: list) -> list:
    """Average the tensor over its last axis."""
    return np.mean(np.asarray(tensor), axis=-1).tolist()


def point_distance(first: list[float], second: list[float]) -> float:
    """Return the Euclidean distance between two points, rounded to six decimals."""
    distance = np.linalg.norm(np.asarray(first) - np.asarray(second))
    return round(float(distance), 6)
