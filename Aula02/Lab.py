# Resolução de Sistemas Lineares

# Eliminação de Gauss

import numpy as np
x=[]

def gaussElimin(C,n,m):
    for k in range (0,n):
        if C[k,k]==0:
            for s in range (k+1,n):
                if C[s,k]!=0:
                    aux=C[k,:]
                    C[k,:]=C[s,:]
                    C[s,:]=aux
        for i in range (k+1,n):
            mik=C[i,k]/C[k,k]
            for j in range (k,m):
                C[i,j]=C[i,j]-mik*C[k,j] 
                      
    return C

A=np.array([[3,5,1,1],[2,2,2,3],[4,7,3,0]])
#transfoma em float
A=A.astype(float)
n = len(A)
m = len(A[0])
X= gaussElimin(A,n,m)
if X[n-1,m-2]==0 and X[n-1,m-1]==0:
    print('o sistema é indeterminado')
elif X[n-1,m-2]==0 and [n-1,m-1]!=0:
    print('o sistema é impossível')
else:
    x = n*[0]
    for i in range(n-1, -1, -1):
        s = sum([A[i][j]*x[j]for j in range(i+1,n)])
        x[i] = (A[i][n] - s)/A[i][i]
    print(x)