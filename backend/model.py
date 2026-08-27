import pickle
import re
from pathlib import Path


# ==========================================
# File Paths
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "scam_model.pkl"
VECTORIZER_PATH = BASE_DIR / "tfidf_vectorizer.pkl"


# ==========================================
# Load Trained Model
# ==========================================

with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)


# ==========================================
# Load TF-IDF Vectorizer
# ==========================================

with open(VECTORIZER_PATH, "rb") as file:
    vectorizer = pickle.load(file)


# ==========================================
# Scam Indicators
# ==========================================

SCAM_INDICATORS = {

    "OTP Request": [
        "otp",
        "one time password",
        "verification code"
    ],

    "Urgent Language": [
        "urgent",
        "immediately",
        "act now",
        "final warning",
        "within 24 hours",
        "today"
    ],

    "Financial Request": [
        "pay",
        "payment",
        "fee",
        "bank details",
        "card details",
        "pin",
        "invest"
    ],

    "Prize or Reward": [
        "won",
        "winner",
        "lottery",
        "reward",
        "cashback",
        "voucher",
        "bonus",
        "prize"
    ],

    "Suspicious Link": [
        "http://",
        "https://",
        "click here",
        "link"
    ],

    "Account Threat": [
        "account blocked",
        "account suspended",
        "account closure",
        "deactivated",
        "disconnected"
    ],

    "Personal Information Request": [
        "aadhaar",
        "password",
        "personal information",
        "identity",
        "bank details"
    ]
}


# ==========================================
# Clean Text
# ==========================================

def clean_text(text):

    text = text.lower()
    text = re.sub(r"\s+", " ", text)

    return text.strip()


# ==========================================
# Detect Scam Indicators
# ==========================================

def detect_indicators(text):

    text = clean_text(text)

    detected = []

    for category, keywords in SCAM_INDICATORS.items():

        for keyword in keywords:

            if keyword in text:
                detected.append(category)
                break

    return detected


# ==========================================
# Determine Scam Category
# ==========================================

def determine_category(indicators):

    if "OTP Request" in indicators:
        return "OTP / Verification Scam"

    if "Suspicious Link" in indicators:
        return "Phishing"

    if "Prize or Reward" in indicators:
        return "Prize / Reward Scam"

    if "Financial Request" in indicators:
        return "Financial Scam"

    if "Account Threat" in indicators:
        return "Account Scam"

    if "Personal Information Request" in indicators:
        return "Identity Theft / Data Scam"

    if "Urgent Language" in indicators:
        return "Urgency-based Scam"

    return "General Scam"


# ==========================================
# Calculate Risk Score
# ==========================================

def calculate_risk(prediction, probability, indicators):

    if prediction == "genuine":

        base_score = (1 - probability) * 100

    else:

        base_score = probability * 100

    indicator_bonus = min(len(indicators) * 4, 20)

    if prediction == "scam":

        risk = base_score + indicator_bonus

    else:

        risk = base_score

    return round(min(max(risk, 0), 100))


# ==========================================
# Analyze Message
# ==========================================

def analyze_message(message):

    message = clean_text(message)

    # Convert message into TF-IDF features
    message_vector = vectorizer.transform([message])

    # Predict scam/genuine
    prediction = model.predict(message_vector)[0]

    # Get probabilities
    probabilities = model.predict_proba(message_vector)[0]

    # Find probability of predicted class
    class_names = model.classes_

    predicted_index = list(class_names).index(prediction)

    probability = probabilities[predicted_index]

    # Detect suspicious indicators
    indicators = detect_indicators(message)

    # Determine category
    if prediction == "scam":

        category = determine_category(indicators)

    else:

        category = "No Scam Detected"

    # Calculate risk
    risk_score = calculate_risk(
        prediction,
        probability,
        indicators
    )

    return {

        "prediction": prediction.upper(),

        "risk_score": risk_score,

        "category": category,

        "indicators": indicators,

        "confidence": round(probability * 100, 2)
    }