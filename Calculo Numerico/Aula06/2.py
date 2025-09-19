import statistics
import pandas as pd
from scipy import stats
from scipy.stats import norm
import statsmodels.api as sm
# não usar numpy array

data = pd.read_csv('water_potability.csv', header=(0))
data.head(25)

X = data[['hardness', 'solids','chloramines']]
y = data[['ph']]
X = sm.add_constant(X)
est = sm.OLS(y, X).fit()
est.summary()