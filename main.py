import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import imblearn
from imblearn.over_sampling import SMOTE

# Generate synthetic employee data
data = {
    'EmployeeID': range(1, 101),
    'Age': np.random.randint(22, 60, 100),
    'Department': np.random.choice(['Sales', 'Marketing', 'Engineering', 'HR'], 100),
    'Salary': np.random.randint(50000, 150000, 100),
    'YearsOfService': np.random.randint(1, 15, 100),
    'Satisfaction': np.random.rand(100),
    'Performance': np.random.rand(100),
    'Attrition': np.random.choice([0, 1], 100, p=[0.8, 0.2]) # 0: No, 1: Yes (Imbalanced)
}

df = pd.DataFrame(data)

# Preprocessing
le = LabelEncoder()
df['Department'] = le.fit_transform(df['Department']) # Encode categorical feature

X = df.drop(['EmployeeID', 'Attrition'], axis=1)
y = df['Attrition']

# Handle imbalanced data using SMOTE
smote = SMOTE(random_state=42)
X_resampled, y_resampled = smote.fit_resample(X, y)

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X_resampled, y_resampled, test_size=0.2, random_state=42)

# Scale numerical features
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Train a Logistic Regression model
model = LogisticRegression(random_state=42)
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy}")
print(classification_report(y_test, y_pred))
print(confusion_matrix(y_test, y_pred))

# Example: Predict attrition risk for a new employee
new_employee = pd.DataFrame({
    'Age': [30],
    'Department': [0], # Sales
    'Salary': [70000],
    'YearsOfService': [3],
    'Satisfaction': [0.7],
    'Performance': [0.6]
})

new_employee_scaled = scaler.transform(new_employee)
prediction = model.predict(new_employee_scaled)

if prediction[0] == 1:
    print("High risk of attrition.")
else:
    print("Low risk of attrition.")