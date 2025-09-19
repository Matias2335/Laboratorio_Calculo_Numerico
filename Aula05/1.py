import numpy as np
import matplotlib.pyplot as plt

# define os dados
x = np.array([2,5,6,8,9,13,15]) 
y = np.array([7,8,10,11,12,14,15]) 
plt.plot(x, y, 'bo')
plt.ylabel("x", fontsize = 15)
plt.xlabel("y", fontsize = 15)
plt.show(True) 

n = np.size(x) 
Sx= np.sum(x)
Sy=np.sum(y)
Sxy=np.sum(x*y)
Sxx=np.sum(x*x)   
a1=(n*Sxy-Sx*Sy)/(n*Sxx-Sx**2)   #Calcula o coeficiente a1 da reta
a0=(Sxx*Sy-Sxy*Sx)/(n*Sxx-Sx**2) #Calcula o coeficiente a0 da reta
print(a1)
print(a0)

def Residuo(x,y,b0,b1):
    n = len(y)
    RS = 0
    for i in range(0,n):
         y_pred=b0+b1*x[i]
         RS = RS + (y[i]-y_pred)**2
    return RS
print('RS:', Residuo(x,y,a0,a1))

#Exemplo 1 – função corrcoef
import numpy as np
x=[2,5,6,8,9,13,15]
y=[7,8,10,11,12,14,15]
correlacao = np.corrcoef(x, y)
print(correlacao)

