import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

# Small dataset of my choice: Hours Studied -> Marks
data = {
    'Hours': [1, 2, 3, 4, 5, 6, 7, 8],
    'Marks': [35, 45, 50, 60, 65, 75, 80, 90]
}
df = pd.DataFrame(data)

X = df[['Hours']]
y = df['Marks']

model = LinearRegression()
model.fit(X, y)

predictions = model.predict(X)

print("Slope:", model.coef_[0])
print("Intercept:", model.intercept_)
print("Predictions:", predictions)
print("MSE:", mean_squared_error(y, predictions))
print("MAE:", mean_absolute_error(y, predictions))
print("R2 Score:", r2_score(y, predictions))