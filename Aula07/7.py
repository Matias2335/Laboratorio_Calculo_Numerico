import numpy as np
import matplotlib.pyplot as plt

# define os dados
x = np.array([2.0,3.0, 4.0, 5.0, 7.0, 10.0])
y = np.array([5.2, 7.8, 10.7, 13, 19.3, 27.5])
plt.plot(x, y, 'bo')
plt.ylabel("x", fontsize = 15)
plt.xlabel("y", fontsize = 15)
plt.show(True)

n = np.size(x)
Sx= np.sum(x)
Sy=np.sum(y)
Sxy=np.sum(x*y)
Sxx=np.sum(x*x)
a1=(n*Sxy-Sx*Sy)/(n*Sxx-Sx**2) #Calcula o coeficiente a1 da reta
a0=(Sxx*Sy-Sxy*Sx)/(n*Sxx-Sx**2) #Calcula o coeficiente a0 da reta
print(a1)
print(a0)

print(" ")

c = a1*100+a0
print(c)
print(" ")

plt.scatter(x, y, color = "b", marker = "o", s = 50)
# prediz os valores
y_pred = a0 + a1*x
# mostra a reta de regressão
plt.plot(x, y_pred, color = "r")

plt.xlabel('x', fontsize = 15)
plt.ylabel('y', fontsize = 15)
plt.show(True)
print(" ")

def Residuo(x,y,b0,b1):
    n = len(y)
    RS = 0
    for i in range(0,n):
        y_pred=b0+b1*x[i]
        RS = RS + (y[i]-y_pred)**2
        return RS
print('RS:', Residuo(x,y,a0,a1))
print(" ")

#Exemplo 1 – função corrcoef
import numpy as np
x=[2.0,3.0, 4.0, 5.0, 7.0, 10.0]
y=[5.2, 7.8, 10.7, 13, 19.3, 27.5]
correlacao = np.corrcoef(x, y)
print(correlacao)
print(" ")

from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

x=[2.0,3.0, 4.0, 5.0, 7.0, 10.0]
y=[5.2, 7.8, 10.7, 13, 19.3, 27.5]
x = np.array(x)
x = x.reshape(-1, 1)
modelo = LinearRegression().fit(x, y)
R2 = r2_score(y, modelo.predict(x))
print('R2:', R2)