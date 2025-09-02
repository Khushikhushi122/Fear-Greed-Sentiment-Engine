import praw

reddit = praw.Reddit(
    client_id="rRQX7Pr0nDQ0VB2dcrV7mg",
    client_secret="Uq40c6yXLU44mjjRUcD-8Utgl11A1Q",
    username="ComfortableFun9072",             # Your Reddit username
    password="das75Prakash",           # 🔐 Replace with the actual password
    user_agent="reddit_scraper by u/ComfortableFun9072"
)

# Test the connection
try:
    print("✅ Logged in as:", reddit.user.me())
except Exception as e:
    print("❌ Login failed:", e)
