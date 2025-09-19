import sympy as sy
import numpy as np
from scipy.interpolate import lagrange
from numpy.polynomial.polynomial import Polynomial
from scipy.interpolate import lagrange
x=[1,7,14]       
y=[10.5,17.7,35.2]  
x = np.array(x)
y = np.array(y)
poly = lagrange(x, y)
Polynomial(poly).coef
poly(10)