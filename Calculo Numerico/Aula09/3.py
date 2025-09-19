import numpy as np
import matplotlib.pyplot as plt
def odeEuler(f,y0,t):
    
    y = np.zeros(len(t))
    y[0] = y0
    for n in range(0,len(t)-1):
        y[n+1] = y[n] + f(y[n],t[n])*(t[n+1] - t[n])
    return y
t = np.linspace(1,1.5,6)
y0 = 2
f = lambda y,t: y-(2*t)/y
y = odeEuler(f,y0,t)
print(y)
plt.plot(t,y,'b.-')
plt.legend(['Euler'])
plt.axis([1,1.5,2,2.6])
plt.grid(True)
plt.show()
