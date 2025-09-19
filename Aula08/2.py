import numpy as np
# Define function to integrate
def f(x):
    return (x+3)/(x**2-1)

# Implementing Simpson's 1/3 
def simpson(x0,xn,n):
    # calculating step size
    h = 2
    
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
result = simpson(2, 10, 4)
print("Integracao resultado por Simpson é: %0.6f" % (result) )