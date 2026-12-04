def minor_matrix(matrix, r_remove, c_remove):  
    small = []

    for i in range(len(matrix)):
        if i == r_remove:
            continue
        new_row = []
        for j in range(len(matrix[i])):
            if j != c_remove:
                new_row.append(matrix[i][j])

        small.append(new_row)
    return small


def det(matrix):
    """Calculate determinant using Laplace expansion along the first row."""
    num = len(matrix)

    if num == 0:
        raise ValueError("Matrix should't be empty.")

    for r in matrix:
        if len(r) != num:
            raise ValueError("Matrix must be square.")

    if num == 1:
        return matrix[0][0]

    if num == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]

    result = 0

    for col in range(num):
        sign = (-1) ** col
        sub_matrix = minor_matrix(matrix, 0, col)
        result += sign * matrix[0][col] * det(sub_matrix)

    return result


def read_matrix():
    n = int(input("Enter matrix size: "))

    if n <= 0:
        raise ValueError("Matrix size must be positive.")

    matrix = []
    print("Enter each row with spaces between numbers:")

    for i in range(n):
        row = list(map(float, input(f"Row {i + 1}: ").split()))

        if len(row) != n:
            raise ValueError("Each row must contain exactly n numbers.")

        matrix.append(row)

    return matrix


if __name__ == "__main__":
    try:
        matrix = read_matrix()
        print("Determinant =", det(matrix))
    except ValueError as error:
        print("Input error:", error)
