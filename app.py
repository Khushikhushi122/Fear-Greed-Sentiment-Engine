from flask import Flask, render_template
import json

app = Flask(__name__)

def calculate_sentiment_percentages(data):
    scores = [item["score"]["compound"]
              for item in data
              if "score" in item and isinstance(item["score"], dict)]

    if not scores:
        return 0.0, 0.0, 0.0

    fear = sum(1 for s in scores if s < -0.05)
    greed = sum(1 for s in scores if s > 0.05)
    neutral = sum(1 for s in scores if -0.05 <= s <= 0.05)
    total = len(scores)

    fear_pct = round((fear / total) * 100, 1)
    greed_pct = round((greed / total) * 100, 1)
    neutral_pct = round((neutral / total) * 100, 1)

    return fear_pct, greed_pct, neutral_pct

@app.route('/')
def index():
    # Twitter
    with open("twitter.json", "r", encoding="utf-8") as f:
        twitter_data = json.load(f)
    twitter_fear, twitter_greed, twitter_neutral = calculate_sentiment_percentages(twitter_data)

    # Reddit
    with open("reddit.json", "r", encoding="utf-8") as f:
        reddit_data = json.load(f)
    reddit_fear, reddit_greed, reddit_neutral = calculate_sentiment_percentages(reddit_data)

    # News
    with open("news.json", "r", encoding="utf-8") as f:
        news_data = json.load(f)
    news_fear, news_greed, news_neutral = calculate_sentiment_percentages(news_data)

    return render_template(
        "dashboard.html",
        twitter_fear=twitter_fear, twitter_greed=twitter_greed, twitter_neutral=twitter_neutral,
        reddit_fear=reddit_fear, reddit_greed=reddit_greed, reddit_neutral=reddit_neutral,
        news_fear=news_fear, news_greed=news_greed, news_neutral=news_neutral
    )

if __name__ == '__main__':
    app.run(debug=True)
