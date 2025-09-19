import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt
# function that returns dy/dt
def model(y,t): 
    dydt = y-(2*t)/y
    return dydt
# initial condition
y1 = 2
# time points
t = np.linspace(1,1.5,6)
# solve ODE
y = odeint(model,y1,t)
print(y)
# plot results
plt.plot(t,y)
plt.xlabel('x')
plt.ylabel('y(x)')
plt.grid(True)
plt.show()