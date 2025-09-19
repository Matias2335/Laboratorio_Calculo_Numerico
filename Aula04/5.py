import matplotlib.pyplot as plt
import numpy as np
from math import *

x = np.linspace(-4,4,20)
y1 = x**2 - 5 
y2=np.sin(x)
# gera dois gráficos simultaneamente
plt.plot(x,y1,x,y2,linewidth = 3)

plt.grid(True)
