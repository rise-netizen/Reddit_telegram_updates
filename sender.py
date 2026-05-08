import asyncio
from telegram import Bot
from datetime import datetime

TELEGRAM_TOKEN = "8666565369:AAEkWAXnj2s4tl_PCI-suuCE8JKCKvIP418"
TELEGRAM_CHAT_ID = "5182720289"
#"5157167767"

def format_message(posts):
    now = datetime.now().strftime("%b %d, %Y")
    message = f"🤖 *Daily AI News & Tips — {now}*\n"
    message += "━━━━━━━━━━━━━━━━━━━━\n\n"

    for i, post in enumerate(posts, 1):
        flair = f"[{post['flair']}] " if post['flair'] else ""
        message += (
            f"*{i}. {flair}{post['title']}*\n"
            f"📌 r/{post['subreddit']}\n"
            f"⬆️ {post['score']} upvotes | 💬 {post['comments']} comments\n"
            f"🔗 [Read Post]({post['permalink']})\n\n"
        )

    message += "━━━━━━━━━━━━━━━━━━━━\n"
    message += "_Powered by Reddit AI communities_"
    return message


async def send_message(posts):
    bot = Bot(token=TELEGRAM_TOKEN)
    message = format_message(posts)

    # Telegram has 4096 char limit — split if needed
    if len(message) > 4096:
        mid = len(posts) // 2
        msg1 = format_message(posts[:mid])
        msg2 = format_message(posts[mid:])
        await bot.send_message(
            chat_id=TELEGRAM_CHAT_ID, text=msg1,
            parse_mode="Markdown", disable_web_page_preview=True
        )
        await bot.send_message(
            chat_id=TELEGRAM_CHAT_ID, text=msg2,
            parse_mode="Markdown", disable_web_page_preview=True
        )
    else:
        await bot.send_message(
            chat_id=TELEGRAM_CHAT_ID, text=message,
            parse_mode="Markdown", disable_web_page_preview=True
        )

    print(f"✅ Sent {len(posts)} posts to Telegram")
