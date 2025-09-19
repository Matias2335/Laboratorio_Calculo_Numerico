import scipy.integrate as si
f= lambda x: x * np.exp(x/2)
i = si.quad(f, 2, 3)
print (i)
