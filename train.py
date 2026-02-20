import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

df = pd.read_csv("data.csv")

X = df[["hours", "attendance", "sleep"]].to_numpy()
Y = df["marks"].to_numpy()

X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.25, random_state=42)

model = LinearRegression()
model.fit(X_train, Y_train)

predictions = model.predict(X_test)

print("Test inputs:\n", X_test)
print("Actual marks:", Y_test)
print("Predicted marks:", predictions)

mae = mean_absolute_error(Y_test, predictions)
print("Mean Absolute Error:", mae)

my_data = np.array([[6, 80, 7]])
my_prediction = model.predict(my_data)
print("Predicted marks for my data:", my_prediction[0])