import os
import json
import requests
from textblob import TextBlob
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get Twitter Bearer Token
bearer_token = os.getenv("TWITTER_BEARER_TOKEN")

if not bearer_token:
    print("❌ Twitter Bearer Token not found in environment variables.")
    exit()

headers = {
    "Authorization": f"Bearer {bearer_token}"
}

query = "stock OR market OR bitcoin OR crypto OR investing lang:en -is:retweet"
url = f"https://api.twitter.com/2/tweets/search/recent?query={query}&max_results=10"

response = requests.get(url, headers=headers)

if response.status_code != 200:
    print(f"❌ Error fetching tweets: {response.status_code} - {response.text}")
    exit()

data = response.json()
tweets_data = []

# Sentiment Scoring Function
def analyze_sentiment(text):
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity
    if polarity < -0.05:
        return -1  # Fear
    elif polarity > 0.05:
        return 1   # Greed
    else:
        return 0   # Neutral

# Process tweets
for tweet in data.get("data", []):
    text = tweet["text"]
    score = analyze_sentiment(text)
    tweets_data.append({
        "text": text,
        "sentiment_score": score
    })

# Save results to twitter.json
with open("twitter.json", "w", encoding="utf-8") as f:
    json.dump(tweets_data, f, indent=2, ensure_ascii=False)

print("✅ Twitter sentiment data saved to twitter.json")
