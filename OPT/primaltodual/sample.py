from scipy.optimize import linprog

c = [-2, -1]
A = [[1, 2],
     [1, 1],
     [1, -1],
     [1, -2]]
b = [10, 6, 2, 1]

bounds = [(0, None), (0, None)]

result = linprog(c, A_ub=A, b_ub=b, bounds=bounds)

print(result)

print(result.status)