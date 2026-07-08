import pandas as pd
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import LabelEncoder
import joblib
import os

# Load dataset
data = pd.read_csv("dataset/dataset.csv")

# Features (Input)
X = data[["Failed_Login", "SQL_Injection", "Port_Scan", "Malware"]]

# Target (Output)
y = data["Attack"]

# Convert labels into numbers
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

# Create Neural Network Model
model = MLPClassifier(
    hidden_layer_sizes=(100, 50),
    activation="relu",
    max_iter=500,
    random_state=42
)

# Train the model
model.fit(X, y_encoded)

# Create model folder if it doesn't exist
os.makedirs("model", exist_ok=True)

# Save model
joblib.dump(model, "model/attack_model.pkl")

# Save label encoder
joblib.dump(label_encoder, "model/label_encoder.pkl")

print("AI Model Trained Successfully!")