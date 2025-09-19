import numpy as np
from scipy.optimize import fsolve
from math import exp
def y(x):
  f=x**2 + np.sin(x) - 5
  return f
R=fsolve(y,3.85) 
print(R)
