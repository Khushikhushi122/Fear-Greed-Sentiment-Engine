import json

# Load sentiment data
with open('reddit_sentiment.json', 'r') as f:
    reddit_scores = json.load(f)

with open('twitter_sentiment.json', 'r') as f:
    twitter_scores = json.load(f)

with open('news_sentiment.json', 'r') as f:
    news_scores = json.load(f)

# Compute averages
avg_reddit = sum(reddit_scores) / len(reddit_scores)
avg_twitter = sum(twitter_scores) / len(twitter_scores)
avg_news = sum(news_scores) / len(news_scores)

# Combine all (equal weights)
final_score = (avg_reddit + avg_twitter + avg_news) / 3

# Final classification
if final_score > 0.05:
    sentiment = "Greed 😃"
elif final_score < -0.05:
    sentiment = "Fear 😟"
else:
    sentiment = "Neutral 😐"

print(f"Average Reddit Score: {avg_reddit:.3f}")
print(f"Average Twitter Score: {avg_twitter:.3f}")
print(f"Average News Score: {avg_news:.3f}")
print(f"\n→ Final Fear and Greed Score: {final_score:.3f} → {sentiment}")
