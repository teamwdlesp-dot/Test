import asyncio
import logging
import random
from datetime import datetime

from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import Application, CommandHandler, ContextTypes

# ==================== TOKEN (HARDCODE) ====================
BOT_TOKEN = "7034670758:AAFKjvbhhx6OB7sW0aHZ3hJSFD_YOOvKAic"   # <-- yaha apna token paste karo

# ==================== LOGGING ====================
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
LOG = logging.getLogger("S4-StartOnlyBot")

# ==================== WELCOME TEXT ====================
def premium_welcome(user_name: str) -> str:
    now = datetime.now().strftime("%d %b %Y • %I:%M %p")
    return f"""
<b>━━━━━━━━━━━━━━━━━━━━━</b>
<b>🔥🔥🔥 WELCOME NEW S4 VERSION 🔥🔥🔥</b>
<b>━━━━━━━━━━━━━━━━━━━━━</b>

<b>👑 Hello, {user_name}!</b>

<b>🎮 This Bot Play With BGMI Servers</b>

<b>✨ S4 Ki Duniya Me Aapka Swagat Hai ✨</b>

<i>🕒 {now}</i>
"""

# ==================== PREMIUM LOADING (DYNAMIC) ====================
async def show_dynamic_progress(
    send_func,
    title: str = "Loading",
    duration: float = 2.0,
    steps: int = 10,
    statuses=None,
):
    filled = "■"
    empty = "□"

    if statuses is None:
        statuses = [
            "🔌 Connecting to S4 network...",
            "🛡️ Securing session...",
            "🎮 Syncing BGMI server routes...",
            "📡 Checking live nodes...",
            "⚙️ Loading premium UI...",
            "✨ Preparing welcome banner...",
            "✅ Finalizing..."
        ]

    msg = await send_func(
        f"⏳ <b>{title}</b>\n[{empty*steps}] 0%\n<i>{statuses[0]}</i>",
        parse_mode=ParseMode.HTML,
        disable_web_page_preview=True
    )

    interval = max(0.10, duration / steps)
    last_status = statuses[0]

    for i in range(1, steps + 1):
        percent = int((i / steps) * 100)
        bar = (filled * i) + (empty * (steps - i))

        # Status pool based on percent (dynamic feel)
        if percent <= 30:
            pool = statuses[:3]
        elif percent <= 70:
            pool = statuses[2:5] if len(statuses) >= 5 else statuses
        else:
            pool = statuses[-3:] if len(statuses) >= 3 else statuses

        new_status = random.choice(pool)
        if new_status == last_status and len(pool) > 1:
            new_status = random.choice([s for s in pool if s != last_status])
        last_status = new_status

        await asyncio.sleep(interval)
        await msg.edit_text(
            f"⏳ <b>{title}</b>\n[{bar}] {percent}%\n<i>{last_status}</i>",
            parse_mode=ParseMode.HTML,
            disable_web_page_preview=True
        )

    return msg

# ==================== ONLY /start ====================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    name = user.first_name if user and user.first_name else "Player"

    loading_msg = await show_dynamic_progress(
        send_func=update.message.reply_text,
        title="S4 Premium Boot",
        duration=2.2,
        steps=10,
        statuses=[
            "🔌 Connecting to S4 network...",
            "🛡️ Securing session...",
            "🎮 Syncing BGMI server routes...",
            "📡 Checking live nodes...",
            "⚙️ Loading premium UI...",
            "✨ Preparing welcome banner...",
            "✅ Done! Welcome ready..."
        ]
    )

    await loading_msg.edit_text(
        premium_welcome(name),
        parse_mode=ParseMode.HTML,
        disable_web_page_preview=True
    )

# ==================== RUN ====================
async def main():
    if not BOT_TOKEN or BOT_TOKEN == "PASTE_YOUR_TOKEN_HERE":
        raise SystemExit("❌ BOT_TOKEN missing! bot.py me BOT_TOKEN me apna token paste karo.")

    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))

    print("✅ Bot running (only /start)...")
    await app.run_polling(close_loop=False)

if __name__ == "__main__":
    asyncio.run(main())
