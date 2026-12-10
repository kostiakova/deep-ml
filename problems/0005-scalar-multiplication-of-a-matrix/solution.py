def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    # Your code here
    for i in range(len(matrix)):
        for j in range(len(matrix)):
            matrix[i][j] *= scalar
    return [[matrix[i][j] for j in range(len(matrix))] for i in range(len(matrix[i]))]