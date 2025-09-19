import numpy as np
import matplotlib.pyplot as plt
from sympy import*
x = np.linspace(-10,10,50)
y = np.sqrt(x**2+1) + np.sin(x)
plt.plot(x,y)

x =  symbols('x')
eq= sqrt(x**2+1)+ sin(x)

diff(eq,x)


x,y=symbols('x y')
y=sqrt(x**2+1)+ sin(x)
integrate(y,x)