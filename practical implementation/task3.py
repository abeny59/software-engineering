# Task 3: Predictive Analytics for Resource Allocation
# Using scikit-learn's built-in Breast Cancer dataset

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score
import pandas as pd

# 1️⃣ Load dataset directly from scikit-learn
dataset = load_breast_cancer()
data = pd.DataFrame(dataset.data, columns=dataset.feature_names)
data['diagnosis'] = dataset.target  # 0 = malignant, 1 = benign

# 2️⃣ Preprocessing (no missing values, just splitting)
X = data.drop('diagnosis', axis=1)
y = data['diagnosis']

# 3️⃣ Split into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 4️⃣ Train a Random Forest model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# 5️⃣ Make predictions
y_pred = model.predict(X_test)

# 6️⃣ Evaluate model performance
accuracy = accuracy_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred, average='weighted')

print("✅ Model Evaluation Results")
print(f"Accuracy: {accuracy:.4f}")
print(f"F1-score: {f1:.4f}")
