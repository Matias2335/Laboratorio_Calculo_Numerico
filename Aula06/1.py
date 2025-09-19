import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
from sklearn import datasets
data = pd.read_csv('water_potability.csv', header=(0))
print("Número de linhas e colunas:",data.shape)
data = data.dropna()
data.head(25)

data = data.to_numpy()
y = data[:,1]
x = data[:,0]
X = np.array(x).reshape(-1, 1)
y = np.array(y)
modelo = LinearRegression().fit(X, y)
print(modelo.intercept_)
print (modelo.coef_)
plt.scatter(X, y)
plt.plot(X, modelo.predict(X), color = 'red')
print("O modelo é: y = %.3f + (%.3f)x" %(modelo.intercept_, modelo.coef_))


X = data[['Hardness', 'Solids','Chloramines']]
y = data[['ph']]
X = sm.add_constant(X)
est = sm.OLS(y, X).fit()
est.summary()