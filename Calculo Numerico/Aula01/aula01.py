from sympy import*
x,y=symbols('x y')
y=1/(x**2+1)
z = integrate(y,x)
print(z)
