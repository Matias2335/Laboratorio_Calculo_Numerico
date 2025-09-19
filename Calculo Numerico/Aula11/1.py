import numpy as np
# Define function to integrate
def f(x):
    return x * np.exp(x/2)

# Implementing Simpson's 1/3 
def simpson(x0,xn,n):
    # calculating step size
    h = (xn - x0) / n
    
    # Finding sum 
    integration = f(x0) + f(xn)
    
    for i in range(1,n):
        k = x0 + i*h
        
        if i%2 == 0:
            integration = integration + 2 * f(k)
        else:
            integration = integration + 4 * f(k)
    
    # Finding final integration value
    integration = integration * h/3
    
    return integration

result = simpson(2, 3, 4)
print("Integracao resultado por Simpson é: %0.6f" % (result) )