from fetch_tweets import fetch_and_save_tweets
from fetch_news import fetch_and_save_news
from fetch_reddit import fetch_and_save_reddit

def run_daily_update():
    print("🚀 Running daily sentiment update...")

    try:
        fetch_and_save_tweets()
        print("✅ Twitter data fetched and saved.")
    except Exception as e:
        print("❌ Error fetching Twitter data:", e)

    try:
        fetch_and_save_news()
        print("✅ News data fetched and saved.")
    except Exception as e:
        print("❌ Error fetching News data:", e)

    try:
        fetch_and_save_reddit()
        print("✅ Reddit data fetched and saved.")
    except Exception as e:
        print("❌ Error fetching Reddit data:", e)

    print("🎯 All sources updated successfully.")

if __name__ == "__main__":
    run_daily_update()
