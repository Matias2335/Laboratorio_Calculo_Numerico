from sympy import Matrix, solve_linear_system
from sympy.abc import x,y,z
m = Matrix(((200,100,500,495),(250,120,400,532.50),(400,80,600,585)))

res = solve_linear_system(m, x,y,z)
print(f'Dólar - Euros: {list(res.values())[0]:.3f}')
print(f'Dólar - Libras: {list(res.values())[1]:.3f}')
print(f'Dólar - Reais: {list(res.values())[2]:.3f}')

"""Resposta:
Dólar - Euros: 0.510
Dólar - Libras: 2.265
Dólar - Reais: 0.333""""