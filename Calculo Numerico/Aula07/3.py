import sympy as sy
import numpy as np
from scipy.interpolate import lagrange
from numpy.polynomial.polynomial import Polynomial
x=[86,93.3,98.9,104.4,110]
y=[1552,1548,1544,1538,1532]
x = np.array(x)
y = np.array(y)
# valor 1 representa o grau do polinomio
z = np.polyfit(x, y, 1)
print(z)
p = np.poly1d(z)
p(3.7)
