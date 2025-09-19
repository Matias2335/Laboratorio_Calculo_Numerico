import numpy as np
import matplotlib.pyplot as plt
from sympy import *         
%matplotlib inline


var_ = np.linspace(-1,4,50)

x = 1

fnc1 = ((3*var_)**2)
fnc2 = np.exp(var_-2)
plt.plot(var_, fnc1, label='((3*x)**2)')
plt.plot(var_, fnc2, label='np.exp(x-2)')

plt.title('irra')
plt.legend()

plt.show()

sx = symbols('x')
fnc = (3*sx**2)*(sx-2)
der = diff(fnc, sx)
print(f'DERIVADA: {der.subs(sx,1)}')
sx,sy = symbols('x y')
sy = sx ** 2
interg = integrate(sy, sx)
interg_def = integrate(sy,(sx,1,3))
print(f'INTEGRAL INDEFINIDA: {interg}')
print(f'INTEGRAL DEFINIDA: {interg_def}')