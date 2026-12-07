# Example 4 
"""
Maximize   z = 60x + 40y
Subject to x <= 25
           y <= 35
           2x + y <= 60
           x, y >= 0

"""
from scipy.optimize import linprog
c = [-60, -40]
A = [[2, 1]]
b = [60]
bounds = [(0, 25), (0, 35)]
result = linprog(c, A_ub = A, b_ub = b, bounds = bounds)
print(result)
print(result.status)