import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

data = pd.read_csv("expense_data.csv")

data["total"] = data["food"] + data["transport"] + data["shopping"] + data["bills"] + np.random.randint(-20, 20, size=len(data))

X = data[["food", "transport", "shopping", "bills"]]
y = data["total"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)
print(f"Model Accurracy: {accuracy * 100:.2f}%")

latest_expense = X.iloc[-1].values.reshape(1, -1)
predicted_total = model.predict(latest_expense)

print("🔮 Predicted Expense for Tomorrow:")
print(f"Food: ₱{X.iloc[-1]['food']:.2f}")
print(f"Transport: ₱{X.iloc[-1]['transport']:.2f}")
print(f"Shopping: ₱{X.iloc[-1]['shopping']:.2f}")
print(f"Bills: ₱{X.iloc[-1]['bills']:.2f}")
print(f"\n Predicted Total Expense for Tomorrow: ₱{predicted_total[0]:.2f}")


y_pred = model.predict(X_test)

plt.scatter(y_test, y_pred)
plt.xlabel("Actual Total")
plt.ylabel("Predicted Total")
plt.title("Actual vs Predicted ")
plt.show()

