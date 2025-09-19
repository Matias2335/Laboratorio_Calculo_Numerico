import sympy as sym
import scipy as sp
import matplotlib.pyplot as plt
x = sym.symbols('x')
y= sym.symbols('y', cls=sym.Function)
sol=sym.Eq(y(x).diff(x)-pow(y(x),2)*x, 0)
sol
soln=sym.dsolve(sol,y(x))
constants = sym.solve([soln.rhs.subs(x,0) - 1]) #condição inicial y(0)=1
display(constants)
resposta=soln.subs(constants)
display(resposta)
func = sym.lambdify(x,resposta.rhs,'numpy')
xx = sp.arange(0,1,.01)
y = func(xx)
plt.figure(1)
plt.grid(True)
plt.plot(xx,y);

