import math

def cholesky_decomposition(A):
    n = len(A)
    L = [[0.0] * n for _ in range(n)]

    for i in range(n):
        for j in range(i + 1):
            sum_val = sum(L[i][k] * L[j][k] for k in range(j))
            if i == j:
                L[i][i] = math.sqrt(A[i][i] - sum_val)
            else:
                L[i][j] = (A[i][j] - sum_val) / L[j][j]
    return L

print("Module 3: Cholesky Decomposition")
print("=" * 50)

n = 3
A = [
    [4.0, 2.0, 1.0],
    [2.0, 5.0, 3.0],
    [1.0, 3.0, 6.0]
]

print(f"Input: {n}x{n} symmetric positive definite matrix")
print("Matrix A:")
for row in A:
    print(row)

L = cholesky_decomposition(A)

print("\nCholesky Lower Triangular Matrix L:")
for row in L:
    print(row)

with open('output_module3.txt', 'w') as f:
    f.write("Module 3: Cholesky Decomposition\n")
    f.write("=" * 50 + "\n")
    f.write(f"Input: {n}x{n} symmetric positive definite matrix\n")
    f.write("Matrix A:\n")
    for row in A:
        f.write(f"{row}\n")
    f.write("\nCholesky Lower Triangular Matrix L:\n")
    for row in L:
        f.write(f"{row}\n")
