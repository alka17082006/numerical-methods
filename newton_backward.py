import numpy as np

# Input number of data points
n = int(input("Enter number of data points: "))

# Input x and y values
x = list(map(float, input("Enter x values: ").split()))
y = list(map(float, input("Enter y values: ").split()))

# Backward difference table
diff = np.zeros((n, n))
diff[:, 0] = y

for j in range(1, n):
    for i in range(n-1, j-1, -1):
        diff[i][j] = diff[i][j-1] - diff[i-1][j-1]

# Input value
xp = float(input("Enter value of x to find y: "))

# Step size
h = x[1] - x[0]

# Parameter p
p = (xp - x[-1]) / h

# Formula
result = y[-1]
term = 1

for i in range(1, n):
    term = term * (p + i - 1) / i
    result += term * diff[n-1][i]

# Output
print("\nInterpolated value at", xp, "is:", round(result, 5))