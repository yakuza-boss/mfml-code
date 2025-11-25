import numpy as np

def gram_schmidt(V):
    U = []
    for v in V:
        v = np.array(v, dtype=float)
        u = v.copy()
        for prev_u in U:
            proj = np.dot(v, prev_u) / np.dot(prev_u, prev_u)
            u = u - proj * prev_u
        U.append(u)
    return U

V = [
    [1, 1, 0],
    [1, 0, 1],
    [0, 1, 1]
]

print("Module 13: Gram-Schmidt Process (Hardcoded Example)")
print("=" * 50)
print("Input basis vectors:")
for i, v in enumerate(V, 1):
    print(f"v{i} = {v}")

U = gram_schmidt(V)

print("\nOrthogonal vectors (Output):")
for i, u in enumerate(U, 1):
    print(f"u{i} = {u}")

with open('output_module13.txt', 'w') as f:
    f.write("Module 13: Gram-Schmidt Process \n")
    f.write("=" * 50 + "\n")
    f.write("Input basis vectors:\n")
    for i, v in enumerate(V, 1):
        f.write(f"v{i} = {v}\n")
    f.write("\nOrthogonal vectors (Output):\n")
    for i, u in enumerate(U, 1):
        f.write(f"u{i} = {u}\n")
