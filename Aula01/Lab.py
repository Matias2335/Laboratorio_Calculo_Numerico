from sympy import *
#definir os símbolos usados
x=symbols('x')
#definir a função
expr=(x**2-2*x)/(cos(x))
#calcular o limite
r=limit(expr,x,9,'-')
print("%.1f" %r)