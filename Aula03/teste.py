

import numpy as np
x = np.array([i for i in range(-4,5,1)]).reshape((1,9))
y=(x+1)**2-np.exp(x);
print(x)
print(y)
