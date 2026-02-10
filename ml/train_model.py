import pandas as pd
import numpy as np
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report


# 1. LOAD DATA
data_path = os.path.join("..", "train.csv")
df = pd.read_csv(data_path)
print("Columns:", df.columns)


# 2. TARGET & FEATURES
y = df["churn"]
X = df.drop("churn", axis=1)


# 3. HANDLE CATEGORICAL DATA
categorical_cols = X.select_dtypes(include=["object"]).columns

encoders = {}

for col in categorical_cols:
    le = LabelEncoder()
    X[col] = le.fit_transform(X[col])
    encoders[col] = le

# Encode target
y = LabelEncoder().fit_transform(y)


# 4. TRAIN TEST SPLIT
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)


# 5. MODEL (HIGH ACCURACY)
model = RandomForestClassifier(n_estimators=300,max_depth=None, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)


# 6. EVALUATION
y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print("\nAccuracy:", acc)
print("\nClassification Report:\n", classification_report(y_test, y_pred))


# 7. SAVE MODEL
os.makedirs("model", exist_ok=True)
joblib.dump(model, "model/churn_model.pkl")
joblib.dump(encoders, "model/encoders.pkl")
print("\n✅ Model saved successfully!")
