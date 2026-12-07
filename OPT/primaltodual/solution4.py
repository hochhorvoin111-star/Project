# Example 6
"""
Maximize    z = 20x + 24y
Subject to  2x + 3y <= 1500
            3x + 2y <= 1500
            x + y <= 600
            y >= 250
            x >= 0
"""
from scipy.optimize import linprog
c = [-20, -24]
A = [
    [2, 3],
    [3, 2]
]
b = [1500, 1500]
bounds = [(0, None), [250, None]]
result = linprog(c, A_ub = A, b_ub = b, bounds = bounds)
print(result)
print(result.status)