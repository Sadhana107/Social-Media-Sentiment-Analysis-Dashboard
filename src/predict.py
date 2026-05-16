import joblib

# Load trained model
model = joblib.load("models/sentiment_model.pkl")

# Load TF-IDF vectorizer
vectorizer = joblib.load("models/vectorizer.pkl")

# Sample text
text = input("Enter a social media comment: ")

# Convert text into vector
text_vector = vectorizer.transform([text])

# Predict sentiment
prediction = model.predict(text_vector)[0]

# Output result
print("\nPredicted Sentiment:", prediction)