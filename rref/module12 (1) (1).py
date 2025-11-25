
import numpy as np

def rref(matrix):
    A = np.array(matrix, dtype=float)
    rows, cols = A.shape
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        pivot = np.argmax(np.abs(A[r:rows, c])) + r
        if np.isclose(A[pivot, c], 0):
            continue
        A[[r, pivot]] = A[[pivot, r]]
        A[r] = A[r] / A[r, c]
        for i in range(rows):
            if i != r:
                A[i] = A[i] - A[i, c] * A[r]
        r += 1
    return A

print("Module 12: Row Reduced Echelon Form (RREF)")
print("=" * 50)

# Example matrix
matrix = [
    [1.0, 2.0, -1.0, -4.0],
    [2.0, 3.0, -1.0, -11.0],
    [-2.0, 0.0, -3.0, 22.0]
]

print("Input matrix:")
for row in matrix:
    print(row)

rref_matrix = rref(matrix)

print("\nRow Reduced Echelon Form:")
for row in rref_matrix:
    print(row)

with open('output_module12.txt', 'w') as f:
    f.write("Module 12: Row Reduced Echelon Form (RREF)\n")
    f.write("=" * 50 + "\n")
    f.write("Input matrix:\n")
    for row in matrix:
        f.write(f"{row}\n")
    f.write("\nRow Reduced Echelon Form:\n")
    for row in rref_matrix:
        f.write(f"{row}\n")
