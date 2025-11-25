def gaussian_elimination(A, n):
    for k in range(n):
        if A[k][k] == 0:
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    A[k], A[i] = A[i], A[k]
                    break
        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            for j in range(k, n + 1):
                A[i][j] -= factor * A[k][j]
    return A

print("Module 11: Gaussian Elimination")
print("=" * 50)

n = 3
A = [
    [2.0, 1.0, -1.0, 8.0],
    [-3.0, -1.0, 2.0, -11.0],
    [-2.0, 1.0, 2.0, -3.0]
]

print(f"Input: {n} variables")
print("Augmented matrix:")
for row in A:
    print(row)

result = gaussian_elimination(A, n)

print("\nUpper Triangular Matrix:")
for row in result:
    print(row)

with open('output_module11.txt', 'w') as f:
    f.write("Module 11: Gaussian Elimination\n")
    f.write("=" * 50 + "\n")
    f.write(f"Input: {n} variables\n")
    f.write("Augmented matrix:\n")
    for row in [[2.0, 1.0, -1.0, 8.0], [-3.0, -1.0, 2.0, -11.0], [-2.0, 1.0, 2.0, -3.0]]:
        f.write(f"{row}\n")
    f.write("\nUpper Triangular Matrix:\n")
    for row in result:
        f.write(f"{row}\n")
