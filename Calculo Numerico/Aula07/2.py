import sympy as sy
import numpy as np
from scipy.interpolate import lagrange
from scipy.interpolate import lagrange
from numpy.polynomial.polynomial import Polynomial
x=[10, 20, 30,40]       
y=[0.19,0.57,0.94,0.99]  
x = np.array(x)
y = np.array(y)
poly = lagrange(x, y)
Polynomial(poly).coef
poly(48)