import numpy as np
x = np.array([i for i in range(-4,5,1)]).reshape((1,9))
y=x**2 + np.sin(x)-5;
print(x)
print(y)
