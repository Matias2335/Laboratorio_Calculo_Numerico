from sympy import Matrix, solve_linear_system
from sympy.abc import x, y,z
system = Matrix(( (1,-2,1,3), (2,2,-1,1),(-1,-1,3,2),))
solve_linear_system(system, x, y, z )