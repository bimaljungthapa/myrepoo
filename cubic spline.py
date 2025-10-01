import numpy as np
import matplotlib.pyplot as plt

# Given data points
x = np.array([0, 1, 2, 3, 4, 5])
y = np.array([0, 0.8, 0.9, 0.1, -0.8, -1])

n = len(x) - 1  # Number of intervals
h = np.diff(x)  # Interval widths
Dy = np.diff(y) # Differences in y

# Step 1: Build matrix A and vector B for the spline system
A = np.zeros((n - 1, n - 1))
B = np.zeros(n - 1)

for i in range(n - 1):
    A[i, i] = 2 * (h[i] + h[i + 1])  # Main diagonal
    if i > 0:
        A[i, i - 1] = h[i]           # Lower diagonal
    if i < n - 2:
        A[i, i + 1] = h[i + 1]       # Upper diagonal
    B[i] = 6 * (Dy[i + 1] / h[i + 1] - Dy[i] / h[i])  # RHS

# Step 2: Solve for second derivatives M (natural spline: M[0] = M[n] = 0)
M = np.zeros(n + 1)
M[1:n] = np.linalg.solve(A, B)

# Step 3: Define evaluation function
def evaluate(x, y, xp_array, n):
    y1 = []
    for xp in xp_array:
        i = np.searchsorted(x, xp) - 1
        i = np.clip(i, 0, n - 1)
        hi = x[i + 1] - x[i]
        t1 = M[i + 1] * (xp - x[i])**3 / (6 * hi)
        t2 = M[i] * (x[i + 1] - xp)**3 / (6 * hi)
        t3 = (y[i + 1] / hi - M[i + 1] * hi / 6) * (xp - x[i])
        t4 = (y[i] / hi - M[i] * hi / 6) * (x[i + 1] - xp)
        yp = t1 + t2 + t3 + t4
        y1.append(yp)
    return np.array(y1)

# Step 4: Evaluate spline at 100 evenly spaced points
xp = np.linspace(min(x), max(x), 100)
yp = evaluate(x, y, xp, n)

# Step 5: Plot the result
plt.plot(xp, yp, "r--", label="Cubic Spline")
plt.plot(x, y, "bo", label="Data Points")
plt.legend()
plt.title("Cubic Spline Interpolation")
plt.grid(True)
plt.xlabel("x")
plt.ylabel("y")
plt.show()
