import math

# Function evaluator
def f(x):
    return eval(func, {
        "x": x,
        "log": math.log,
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "exp": math.exp
    })

# Numerical derivative (important 🔥)
def df(x):
    h = 0.00001
    return (f(x + h) - f(x - h)) / (2 * h)

# Input
func = input("Enter function (use x ): ")

# Auto fix power
func = func.replace("^", "**")

# Initial guess
x = float(input("Enter initial guess: "))

# Iterations
n = int(input("Enter number of iterations: "))

print("\nIter   x       f(x)")

# Newton-Raphson
for i in range(1, n + 1):
    try:
        x1 = x - f(x)/df(x)
    except:
        print("Error! Derivative became zero or invalid.")
        break

    print(i, "  ", round(x,5), "  ", round(f(x),5))

    if abs(x1 - x) < 1e-6:
        x = x1
        break

    x = x1

print("\nApproximate root is:", round(x,5))