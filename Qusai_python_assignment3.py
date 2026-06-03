# Qusai_python_assignment3.py
# Advanced Programming - Assignment #3
# Matrix Operations using Pure Python and NumPy

import numpy as np


# -----------------------------
# Part 1: Matrix Operations using only Python
# -----------------------------

def add_matrices(A, B):
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        return None

    result = []

    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(A[i][j] + B[i][j])
        result.append(row)

    return result


def multiply_matrices(A, B):
    if len(A[0]) != len(B):
        return None

    result = []

    for i in range(len(A)):
        row = []
        for j in range(len(B[0])):
            total = 0
            for k in range(len(B)):
                total += A[i][k] * B[k][j]
            row.append(total)
        result.append(row)

    return result


def get_minor(matrix, row, column):
    minor = []

    for i in range(len(matrix)):
        if i != row:
            new_row = []
            for j in range(len(matrix)):
                if j != column:
                    new_row.append(matrix[i][j])
            minor.append(new_row)

    return minor


def determinant(matrix):
    if len(matrix) != len(matrix[0]):
        return None

    if len(matrix) == 1:
        return matrix[0][0]

    if len(matrix) == 2:
        return (matrix[0][0] * matrix[1][1]) - (matrix[0][1] * matrix[1][0])

    det = 0

    for column in range(len(matrix)):
        sign = (-1) ** column
        det += sign * matrix[0][column] * determinant(get_minor(matrix, 0, column))

    return det


def inverse_matrix(matrix):
    det = determinant(matrix)

    if det == 0 or det is None:
        return None

    if len(matrix) == 2:
        a = matrix[0][0]
        b = matrix[0][1]
        c = matrix[1][0]
        d = matrix[1][1]

        return [
            [d / det, -b / det],
            [-c / det, a / det]
        ]

    cofactors = []

    for i in range(len(matrix)):
        cofactor_row = []
        for j in range(len(matrix)):
            minor = get_minor(matrix, i, j)
            cofactor_value = ((-1) ** (i + j)) * determinant(minor)
            cofactor_row.append(cofactor_value)
        cofactors.append(cofactor_row)

    adjugate = transpose_matrix(cofactors)
    inverse = []

    for i in range(len(adjugate)):
        row = []
        for j in range(len(adjugate)):
            row.append(adjugate[i][j] / det)
        inverse.append(row)

    return inverse


def transpose_matrix(matrix):
    result = []

    for i in range(len(matrix[0])):
        row = []
        for j in range(len(matrix)):
            row.append(matrix[j][i])
        result.append(row)

    return result


def solve_linear_system(A, b):
    inv_A = inverse_matrix(A)

    if inv_A is None:
        return None

    b_column = []

    for value in b:
        b_column.append([value])

    solution = multiply_matrices(inv_A, b_column)

    final_solution = []

    for row in solution:
        final_solution.append(row[0])

    return final_solution


# -----------------------------
# Part 2: Matrix Operations using NumPy built-in functions
# -----------------------------

def numpy_operations(A, B, b):
    A_np = np.array(A)
    B_np = np.array(B)
    b_np = np.array(b)

    print("\nUsing NumPy Built-in Functions:")
    print("A + B =")
    print(np.add(A_np, B_np))

    print("\nA . B =")
    print(np.dot(A_np, B_np))

    print("\ndet(A) =")
    print(np.linalg.det(A_np))

    print("\nInverse of A =")
    print(np.linalg.inv(A_np))

    print("\nSolution of Ax = b:")
    print(np.linalg.solve(A_np, b_np))


def print_matrix(matrix):
    if matrix is None:
        print("Operation cannot be completed.")
    else:
        for row in matrix:
            print(row)


def main():
    A = [
        [4, 7],
        [2, 6]
    ]

    B = [
        [1, 3],
        [5, 2]
    ]

    b = [1, 0]

    print("Matrix A:")
    print_matrix(A)

    print("\nMatrix B:")
    print_matrix(B)

    print("\nVector b:")
    print(b)

    print("\nUsing Pure Python Functions:")

    print("\nA + B =")
    print_matrix(add_matrices(A, B))

    print("\nA . B =")
    print_matrix(multiply_matrices(A, B))

    print("\ndet(A) =")
    print(determinant(A))

    print("\nInverse of A =")
    print_matrix(inverse_matrix(A))

    print("\nSolution of Ax = b:")
    print(solve_linear_system(A, b))

    numpy_operations(A, B, b)


main()
