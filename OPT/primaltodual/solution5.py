# Example 7
"""
Max        z = 250x + 290y
Subjet to  16x + 12y <= 100
           8x + 16y <= 80
           x, y >= 0
"""
from scipy.optimize import linprog
c = [-250, -290]
A = [[16, 12],
     [8, 16]]
b = [100, 80]
bounds = [(0, None), (0, None)]
result = linprog(c, A_ub = A, b_ub = b, bounds = bounds)
print(result)
print(result.status)