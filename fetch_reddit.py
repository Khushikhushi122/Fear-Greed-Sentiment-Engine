import praw
import json
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# Initialize Reddit instance
reddit = praw.Reddit(
    client_id="rRQX7Pr0nDQ0VB2dcrV7mg",
    client_secret="Uq40c6yXLU44mjjRUcD-8Utgl11A1Q",
    username="ComfortableFun9072",
    password="das75Prakash",
    user_agent="FearGreedEngine"
)

analyzer = SentimentIntensityAnalyzer()
subreddit = reddit.subreddit("StockMarket")

print("Fetching Reddit posts...\n")

results = []

for submission in subreddit.hot(limit=10):
    text = submission.title + " " + submission.selftext
    score = analyzer.polarity_scores(text)
    sentiment = "Fear 😟" if score["compound"] < -0.05 else "Greed 😃" if score["compound"] > 0.05 else "Neutral 😐"
    
    print(f"Title: {submission.title}")
    print(f"Sentiment Score: {score}")
    print(f"→ {sentiment}\n")

    results.append({
        "text": text,
        "sentiment": score
    })

# Save to reddit.json
with open("reddit.json", "w") as f:
    json.dump(results, f, indent=2)

print("✅ Reddit data saved to reddit.json")
