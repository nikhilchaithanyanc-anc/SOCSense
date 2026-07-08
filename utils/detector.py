import joblib
import pandas as pd

# Load the trained AI model
model = joblib.load("model/attack_model.pkl")

# Load the label encoder
label_encoder = joblib.load("model/label_encoder.pkl")


def detect_attack(log):

    # Convert log into AI features
    features = [
        1 if "Failed password" in log else 0,
        1 if "DROP TABLE" in log else 0,
        1 if "nmap" in log.lower() or "port scan" in log.lower() else 0,
        1 if "malware" in log.lower() else 0
    ]

    # Convert features into a DataFrame
    feature_df = pd.DataFrame(
        [features],
        columns=["Failed_Login", "SQL_Injection", "Port_Scan", "Malware"]
    )

    # AI Prediction
    prediction = model.predict(feature_df)[0]

    # Confidence Score
    probabilities = model.predict_proba(feature_df)[0]
    confidence = max(probabilities) * 100

    # Convert prediction back to attack name
    attack = label_encoder.inverse_transform([prediction])[0]

    # Return response
    if attack == "Failed Login":
        return (
            attack,
            "Medium",
            "The AI detected a failed login attempt.",
            [
                "Check authentication logs.",
                "Verify the source IP.",
                "Enable Multi-Factor Authentication."
            ],
            confidence
        )

    elif attack == "SQL Injection":
        return (
            attack,
            "Critical",
            "The AI detected a possible SQL Injection attack.",
            [
                "Validate user input.",
                "Block suspicious requests.",
                "Review database logs."
            ],
            confidence
        )

    elif attack == "Port Scan":
        return (
            attack,
            "High",
            "The AI detected a possible port scanning activity.",
            [
                "Block the suspicious IP.",
                "Review firewall logs.",
                "Monitor network traffic."
            ],
            confidence
        )

    elif attack == "Malware":
        return (
            attack,
            "High",
            "The AI detected possible malware activity.",
            [
                "Disconnect the infected machine.",
                "Run an antivirus scan.",
                "Investigate running processes."
            ],
            confidence
        )

    else:
        return (
            "Unknown",
            "Low",
            "No attack detected.",
            [
                "Continue monitoring."
            ],
            confidence
        )