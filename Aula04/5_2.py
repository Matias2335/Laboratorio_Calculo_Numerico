import numpy as np
def f(x):
    return x**2 + np.sin(x) - 5


valor_em_menos_3 = f(-3)
valor_em_3 = f(3)

sinais_opostos = valor_em_menos_3 * valor_em_3 < 0

print(f"f(-3) = {valor_em_menos_3}")
print(f"f(3) = {valor_em_3}")