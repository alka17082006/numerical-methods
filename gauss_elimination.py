import numpy as np

# Input number of variables
n = int(input("Enter number of variables: "))

# Input coefficient matrix
A = []
print("Enter coefficients row-wise:")
for i in range(n):
    row = list(map(float, input().split()))
    A.append(row)

# Input constant matrix
B = []
print("Enter constants:")
for i in range(n):
    B.append(float(input()))

A = np.array(A)
B = np.array(B)

# 🔥 Forward Elimination
for i in range(n):
    for j in range(i+1, n):
        if A[i][i] == 0:
            print("Mathematical Error (Division by zero)")
            exit()

        ratio = A[j][i] / A[i][i]

        for k in range(n):
            A[j][k] = A[j][k] - ratio * A[i][k]

        B[j] = B[j] - ratio * B[i]

# 🔥 Back Substitution
X = np.zeros(n)

for i in range(n-1, -1, -1):
    X[i] = B[i]

    for j in range(i+1, n):
        X[i] -= A[i][j] * X[j]

    X[i] = X[i] / A[i][i]

# Output
print("\nSolution:")
for i in range(n):
    print(f"x{i+1} =", round(X[i], 5))