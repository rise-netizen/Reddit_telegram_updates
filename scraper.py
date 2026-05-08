import requests

SUBREDDITS = "artificial+MachineLearning+ChatGPT+AItools+OpenAI+singularity+LocalLLaMA"

def fetch_ai_posts(limit=25):
    """
    Fetch latest posts and filter by high engagement.
    Returns top 10 sorted by engagement score.
    """
    url = f"https://www.reddit.com/r/{SUBREDDITS}/new.json"
    params = {"limit": limit}
    # Reddit blocks generic User-Agents. Use a custom, descriptive one.
    headers = {"User-Agent": "python:reddit-telegram-bot:v1.0 (by /u/your_username)"}

    try:
        response = requests.get(url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()
    except Exception as e:
        print(f"❌ Error fetching posts: {e}")
        return []

    posts = []
    for post in data["data"]["children"]:
        p = post["data"]

        # Skip stickied/pinned mod posts
        if p.get("stickied"):
            continue

        posts.append({
            "title": p["title"],
            "score": p["score"],
            "upvote_ratio": p.get("upvote_ratio", 0),
            "comments": p["num_comments"],
            "subreddit": p["subreddit"],
            "url": p["url"],
            "permalink": f"https://reddit.com{p['permalink']}",
            "flair": p.get("link_flair_text", ""),
            "created_utc": p["created_utc"]
        })

    # Sort by engagement score (upvotes + comments weighted)
    posts.sort(key=lambda x: x["score"] + (x["comments"] * 3), reverse=True)

    return posts[:10]


if __name__ == "__main__":
    posts = fetch_ai_posts()
    for i, p in enumerate(posts, 1):
        print(f"{i}. [{p['subreddit']}] {p['title']}")
        print(f"   ⬆️ {p['score']} | 💬 {p['comments']} comments")
        print(f"   🔗 {p['permalink']}\n")
