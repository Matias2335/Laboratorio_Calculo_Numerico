import pandas as pd
import statsmodels.api as sm

df = pd.read_excel("PRODUCAO_LEITE.xlsm")
print(df.head(25))
X = df[["longitude", "latitude", "dist_cap"]]
y = df[["peso"]]
X = sm.add_constant(X)
est = sm.OLS(y, X).fit()
est.summary()
