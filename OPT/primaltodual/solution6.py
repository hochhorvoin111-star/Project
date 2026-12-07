# Example 8
"""
Maximize     z = x + y
Subject to   2x + 5y <= 20
             x >= 20
             y >= 10 
             x <= 50
             y <= 50
             x, y >= 0

"""
from scipy.optimize import linprog
c = [-1, -1]
A = [[2, 5]]
b = [20]
bounds = [(20, 50), (10, 50)]
result = linprog(c, A_ub = A, b_ub = b, bounds = bounds)
print(result)
print(result.status)