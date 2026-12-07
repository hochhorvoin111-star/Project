# Example 3
"""

Minimize z = 20x + 40y

Subject to:

36x + 6y ≥ 108 
3x + 12y ≥ 36 
20x + 10y ≥ 100 
x, y ≥ 0

"""
from scipy.optimize import linprog
c = [20, 40]
A = [[-6, -1],
     [-1, -4],
     [-2, -1]]
b = [-18, -12, -10]

bounds = [(0, None), (0, None)]

result = linprog(c, A_ub=A, b_ub=b, bounds=bounds)
print(result)

print(result.status)