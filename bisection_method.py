import math

def f(x):
    return eval(func)

# Input
func = input("Enter function (use x, ** for power): ")

start = float(input("Enter starting value: "))
end = float(input("Enter ending value: "))
step = float(input("Enter step size : "))


x = start
found = False

while x <= end:
    x1 = x
    x2 = x + step

    if f(x1) * f(x2) < 0:
        a = x1
        b = x2
        print("Valid interval:")
        print("a =", round(a,5), ", b =", round(b,5))
        found = True
        break

    x += step

if not found:
    print("No valid interval found in given range!")
    exit()

# Bisection iterations
n = int(input("\nEnter number of iterations: "))

print("\nIter   a       b       c       f(c)")

for i in range(1, n + 1):
    c = (a + b) / 2

    print(i, "  ", round(a,5), "  ", round(b,5), "  ", round(c,5), "  ", round(f(c),5))

    if f(c) == 0:
        break
    elif f(a) * f(c) < 0:
        b = c
    else:
        a = c

print("\nApproximate root is:", round(c,5))