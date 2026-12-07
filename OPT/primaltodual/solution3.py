# Example 5
"""
Maximize    z = 40x + 30y
Subject to  2x + y <= 1000
            x + y <= 800
            x <= 400
            y <= 700
            x, y >= 0

"""
from scipy.optimize import linprog
c = [-40, -30]
A = [[2, 1],
     [1, 1]]
b = [1000, 800]
bounds = [(0, 400), (0, 700)]
result = linprog(c, A_ub = A, b_ub = b, bounds = bounds)
print(result)
print(result.status)