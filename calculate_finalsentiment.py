import json
import os

# Load compound scores from a file and key name
def load_compound_scores(filename, score_key='sentiment'):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
        scores = []
        for item in data:
            sentiment = item.get(score_key)
            if sentiment and isinstance(sentiment, dict):
                compound = sentiment.get('compound')
                if compound is not None:
                    scores.append(compound)
        print(f"✅ Loaded {len(scores)} scores from {filename}: {scores}")
        return scores
    except Exception as e:
        print(f"❌ Error reading {filename}: {e}")
        return []

# Load scores from files
twitter_scores = load_compound_scores("twitter.json", score_key='score')   # <-- NOTE THIS CHANGE
reddit_scores = load_compound_scores("reddit.json")
news_scores = load_compound_scores("news.json")

# Average calculation
def average_score(scores):
    return sum(scores) / len(scores) if scores else 0

avg_twitter = average_score(twitter_scores)
avg_reddit = average_score(reddit_scores)
avg_news = average_score(news_scores)

# Final score
final_score = (avg_twitter + avg_reddit + avg_news) / 3

# Sentiment label
if final_score < -0.05:
    sentiment = "Fear 😟"
elif final_score > 0.05:
    sentiment = "Greed 😃"
else:
    sentiment = "Neutral 😐"

# Output
print("📊 Average Twitter Score:", round(avg_twitter, 3))
print("📊 Average Reddit Score:", round(avg_reddit, 3))
print("📊 Average News Score:", round(avg_news, 3))
print("\n🎯 Final Sentiment Score:", round(final_score, 3))
print("📈 Market Sentiment:", sentiment)
