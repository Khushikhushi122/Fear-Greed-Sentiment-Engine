import requests
import json
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

def fetch_and_save_news():
    API_KEY = '32e56270a63c47478adebd00f07bc7d2'
    URL = f"https://newsapi.org/v2/everything?q=stock%20market&language=en&pageSize=10&apiKey={API_KEY}"

    analyzer = SentimentIntensityAnalyzer()
    results = []

    try:
        response = requests.get(URL)
        data = response.json()

        if data.get("status") != "ok":
            print("❌ Failed to fetch news:", data.get("message", "Unknown error"))
            return

        print("📰 Analyzing news articles...\n")

        for article in data.get("articles", []):
            title = article.get("title", "") or ""
            description = article.get("description", "") or ""
            text = title + ". " + description

            sentiment = analyzer.polarity_scores(text)
            compound = sentiment["compound"]
            sentiment_label = "😟 Fear" if compound < -0.05 else "😃 Greed" if compound > 0.05 else "😐 Neutral"

            print(f"🗞️ Title: {title}")
            print("Sentiment Score:", sentiment)
            print("→", sentiment_label)
            print("-" * 60)

            results.append({
                "title": title,
                "description": description,
                "sentiment": sentiment,
                "label": sentiment_label
            })

        # Save to news.json
        with open("news.json", "w") as f:
            json.dump(results, f, indent=2)

        print("\n✅ News data saved to news.json")

    except Exception as e:
        print("❌ Error:", str(e))

if __name__ == "__main__":
    fetch_and_save_news()
