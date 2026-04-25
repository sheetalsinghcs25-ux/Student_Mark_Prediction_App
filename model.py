import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import pickle

# Load data
data = pd.read_csv("student_data.csv")

X = data[['Study Hours', 'Attendance', 'Previous Marks']]
y = data['Final Marks']

# Train + Temp split
X_train, X_temp, y_train, y_temp = train_test_split(X, y, test_size=0.3, random_state=42)

# Validation + Test split
X_val, X_test, y_val, y_test = train_test_split(X_temp, y_temp, test_size=0.5, random_state=42)

# Model
model = LinearRegression()
model.fit(X_train, y_train)

# Accuracy
print("Training Accuracy:", model.score(X_train, y_train))
print("Validation Accuracy:", model.score(X_val, y_val))
print("Testing Accuracy:", model.score(X_test, y_test))

# Save model
pickle.dump(model, open("model.pkl", "wb"))

print("Model ready!")