from sympy import symbols, Eq, solve


parafuso, porcas, arruelas = symbols('parafuso porcas arruelas')

eq1 = Eq(12 * 200 * parafuso + 10 * 400 * porcas + 9 * 200 * arruelas, 3864)
eq2 = Eq(11 * 200 * parafuso + 9 * 400 * porcas + 7 * 200 * arruelas, 3450)
eq3 = Eq(15 * 200 * parafuso + 12 * 400 * porcas + 6 * 200 * arruelas, 4482)


solucao = solve((eq1, eq2, eq3), (parafuso, porcas, arruelas))


formatada = f"Parafusos: {solucao[parafuso]:.2f} ; Porcas: {solucao[porcas]:.2f} ; Arruelas: {solucao[arruelas]:.2f}"
formatada
