import pandas as pd
import re
import nltk
from nltk.corpus import stopwords

nltk.download('stopwords')

STOPWORDS = set(stopwords.words('english'))

def clean_text(text):
    text = text.lower()

    text = re.sub(r"http\\S+", "", text)

    text = re.sub(r"[^a-zA-Z\\s]", "", text)

    words = text.split()

    words = [word for word in words if word not in STOPWORDS]

    return " ".join(words)

df = pd.read_csv("data/raw/social_media_sentiment.csv")

df["cleaned_text"] = df["text"].apply(clean_text)

df.to_csv("data/processed/cleaned_sentiment_data.csv", index=False)

print(df.head())

print("Preprocessing completed successfully.")