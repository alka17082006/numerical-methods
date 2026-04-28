import math

# Function evaluator (user-friendly)
def f(x):
    return eval(func, {
        "x": x,
        "log": math.log,
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "exp": math.exp
    })

# Input function
func = input("Enter function (use x): ")

# Auto fix power symbol
func = func.replace("^", "**")

# Range input
start = float(input("Enter starting value: "))
end = float(input("Enter ending value: "))
step = float(input("Enter step size : "))

print("\nSearching for valid interval...")

# 🔥 Improved interval detection
x = start
found = False

try:
    prev = f(x)
except:
    prev = None

while x <= end:
    x = x + step

    try:
        curr = f(x)

        if prev is not None and prev * curr < 0:
            a = x - step
            b = x
            print("Valid interval found:")
            print("a =", round(a,5), ", b =", round(b,5))
            found = True
            break

        prev = curr

    except:
        prev = None  # skip invalid points like log(0)

if not found:
    print("No valid interval found in given range!")
    exit()

# Iterations
n = int(input("\nEnter number of iterations: "))

print("\nIter   a       b       c       f(c)")

# 🔥 Regula Falsi Method
for i in range(1, n + 1):
    c = (a*f(b) - b*f(a)) / (f(b) - f(a))

    print(i, "  ", round(a,5), "  ", round(b,5), "  ", round(c,5), "  ", round(f(c),5))

    if abs(f(c)) < 1e-6:
        break
    elif f(a) * f(c) < 0:
        b = c
    else:
        a = c

print("\nApproximate root is:", round(c,5))