from sympy import *
x=symbols('x')
eq=(x**2-2*x)/(cos(x))
r=diff(eq,x)
print(r)
