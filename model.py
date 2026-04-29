import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load data
data = pd.read_csv("transactions.csv")

# Feature engineering
data["is_night"] = data["hour"].apply(lambda x: 1 if x < 6 else 0)
data["high_amount"] = data["amount"].apply(lambda x: 1 if x > 5000 else 0)

# Encoding
data = pd.get_dummies(data, drop_first=True)

X = data.drop("is_fraud", axis=1)
y = data["is_fraud"]

# Train model
model = RandomForestClassifier()
model.fit(X, y)

# Save model
pickle.dump(model, open("model.pkl", "wb"))