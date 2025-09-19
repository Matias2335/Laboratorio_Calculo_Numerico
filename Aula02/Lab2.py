#Resolve com solve
import numpy as np
#cria a matriz A
matriz_A=np.matrix([[3,5,1],[2,2,2],[4,7,3]])
#calcula o determinante de A
D=np.linalg.det(matriz_A)
print(round(D,2))
#cria a matriz B
matriz_B=([[7],[7],[13]])
sol=np.linalg.solve(matriz_A,matriz_B)
print(sol)