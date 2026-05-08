import asyncio
import schedule
import time
from scraper import fetch_ai_posts
from sender import send_message

async def run_bot():
    print("🔍 Fetching latest AI posts...")
    posts = fetch_ai_posts(limit=25)

    if not posts:
        print("⚠️ No posts found")
        return

    print(f"✅ Found {len(posts)} posts, sending to Telegram...")
    await send_message(posts)

def job():
    asyncio.run(run_bot())

# Schedule: runs every day at 12:47 AM
# schedule.every().day.at("00:47").do(job)

print("🤖 Bot started (Run-once mode)!")
# print("📅 Will send posts daily at 12:47 AM")

# Run once immediately on start
job()

# Keep running
# while True:
#     schedule.run_pending()
#     time.sleep(60)
