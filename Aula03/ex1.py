from scipy.optimize import fsolve
from math import *
def y(x):
  f = x**2 + sin(x) - 5 
  return f
R=fsolve(y,2.3) # valor inicial para fsolve
print(R)
