import numpy as np

# Input number of data points
n = int(input("Enter number of data points: "))

# Input x and y values
x = list(map(float, input("Enter x values: ").split()))
y = list(map(float, input("Enter y values: ").split()))

# Create forward difference table
diff = np.zeros((n, n))
diff[:, 0] = y

for j in range(1, n):
    for i in range(n - j):
        diff[i][j] = diff[i + 1][j - 1] - diff[i][j - 1]

# Input value to interpolate
xp = float(input("Enter value of x to find y: "))

h = x[1] - x[0]
p = (xp - x[0]) / h

# Newton Forward formula
result = y[0]
term = 1

for i in range(1, n):
    term = term * (p - i + 1) / i
    result = result + term * diff[0][i]

print("\nInterpolated value at", xp, "is:", round(result, 5))