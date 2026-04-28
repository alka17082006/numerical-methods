import numpy as np

# Input size
n = int(input("Enter number of variables: "))

# Input matrix A
A = []
print("Enter coefficient matrix (row-wise):")
for i in range(n):
    row = list(map(float, input().split()))
    A.append(row)

# Input B
B = []
print("Enter constant terms:")
for i in range(n):
    B.append(float(input()))

A = np.array(A)
B = np.array(B)

# Initial guess (all zeros)
x = np.zeros(n)

# Number of iterations
iterations = int(input("Enter number of iterations: "))

print("\nIter   Values")

# Jacobi Method
for k in range(1, iterations + 1):
    x_new = np.zeros(n)
    
    for i in range(n):
        s = 0
        for j in range(n):
            if j != i:
                s += A[i][j] * x[j]
        
        x_new[i] = (B[i] - s) / A[i][i]
    
    print(k, "  ", [round(val,5) for val in x_new])
    
    x = x_new.copy()

# Final Output
print("\nApproximate Solution:")
for i in range(n):
    print(f"x{i+1} =", round(x[i],5))