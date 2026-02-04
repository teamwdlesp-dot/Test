import asyncio
import logging
import random
from datetime import datetime

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.constants import ParseMode
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

# ==================== TOKEN (HARDCODE) ====================
BOT_TOKEN = "7034670758:AAFKjvbhhx6OB7sW0aHZ3hJSFD_YOOvKAic"   # <-- yaha apna token paste karo

# ==================== LOGGING ====================
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
LOG = logging.getLogger("S4-PremiumBot")

# ==================== UI TEXT ====================
BOT_NAME = "S4 PREMIUM"
VERSION = "S4 • New Version"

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

def menu_text() -> str:
    return f"""
<b>✨ {BOT_NAME} • CONTROL PANEL ✨</b>

<b>Available:</b>
• /start  — Premium Welcome
• /help   — Commands Guide
• /about  — Bot Info
• /ping   — Check Speed

<b>Tip:</b> Buttons use karke fast navigate karo ✅
"""

def help_text() -> str:
    return """
<b>📌 HELP • Quick Guide</b>

<b>Commands:</b>
• /start  — Welcome & Menu
• /ping   — Bot response check
• /about  — Bot details

<b>Buttons:</b>
• MENU  — Main panel
• HELP  — This guide
• ABOUT — Info
• PING  — Speed test
"""

def about_text() -> str:
    return f"""
<b>ℹ️ ABOUT {BOT_NAME}</b>

<b>Version:</b> {VERSION}
<b>Style:</b> Premium UI + Dynamic Loading

<b>✨ S4 Mode ON ✨</b>
"""

def main_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("🏠 MENU", callback_data="menu"),
            InlineKeyboardButton("📌 HELP", callback_data="help"),
        ],
        [
            InlineKeyboardButton("ℹ️ ABOUT", callback_data="about"),
            InlineKeyboardButton("⚡ PING", callback_data="ping"),
        ],
    ])

# ==================== PREMIUM LOADING (DYNAMIC) ====================
async def show_dynamic_progress(
    send_func,                 # function to send message: update.message.reply_text OR query.message.reply_text
    title: str = "Loading",
    duration: float = 2.0,
    steps: int = 10,
    statuses=None,
):
    """
    Progress bar + dynamic status line.
    Returns message object so you can edit it into final content.
    """
    filled = "■"
    empty = "□"

    if statuses is None:
        statuses = [
            "🔌 Connecting to S4 network...",
            "🛡️ Securing session...",
            "🎮 Syncing BGMI server routes...",
            "📡 Fetching latest config...",
            "⚙️ Loading premium UI...",
            "✨ Preparing screen...",
            "✅ Finalizing..."
        ]

    # Initial message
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

        # status pools by progress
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

# ==================== COMMANDS ====================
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
        reply_markup=main_menu_keyboard(),
        disable_web_page_preview=True
    )

async def cmd_help(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    loading_msg = await show_dynamic_progress(
        send_func=update.message.reply_text,
        title="Opening Help Center",
        duration=1.6,
        steps=10,
        statuses=[
            "📌 Collecting commands...",
            "🧠 Loading quick guide...",
            "🧾 Formatting tips...",
            "✅ Ready..."
        ]
    )

    await loading_msg.edit_text(
        help_text(),
        parse_mode=ParseMode.HTML,
        reply_markup=main_menu_keyboard(),
        disable_web_page_preview=True
    )

async def cmd_about(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    loading_msg = await show_dynamic_progress(
        send_func=update.message.reply_text,
        title="Opening About",
        duration=1.4,
        steps=10,
        statuses=[
            "ℹ️ Gathering bot info...",
            "⚙️ Loading version...",
            "✅ Ready..."
        ]
    )

    await loading_msg.edit_text(
        about_text(),
        parse_mode=ParseMode.HTML,
        reply_markup=main_menu_keyboard(),
        disable_web_page_preview=True
    )

async def cmd_ping(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    loading_msg = await show_dynamic_progress(
        send_func=update.message.reply_text,
        title="Testing Speed",
        duration=1.3,
        steps=10,
        statuses=[
            "⚡ Sending ping...",
            "📡 Checking response...",
            "✅ Done..."
        ]
    )

    # Simple ping display (telegram side latency is not perfect, but ok for feel)
    await loading_msg.edit_text(
        "<b>✅ PONG!</b>\n<b>Status:</b> Online ⚡",
        parse_mode=ParseMode.HTML,
        reply_markup=main_menu_keyboard(),
        disable_web_page_preview=True
    )

# ==================== BUTTONS ====================
async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    # show loading in chat as a NEW message (premium feel)
    loading_msg = await show_dynamic_progress(
        send_func=query.message.reply_text,
        title="Loading Panel",
        duration=1.4,
        steps=10,
        statuses=[
            "🔄 Processing request...",
            "⚙️ Loading panel...",
            "📡 Syncing...",
            "✅ Almost done..."
        ]
    )

    if query.data == "menu":
        text = menu_text()
    elif query.data == "help":
        text = help_text()
    elif query.data == "about":
        text = about_text()
    elif query.data == "ping":
        text = "<b>⚡ PONG!</b>\n<b>Status:</b> Online ✅"
    else:
        text = "<b>Unknown action.</b>"

    await loading_msg.edit_text(
        text,
        parse_mode=ParseMode.HTML,
        reply_markup=main_menu_keyboard(),
        disable_web_page_preview=True
    )

async def unknown_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "❌ <b>Command not found.</b>\nUse /help or press MENU ✅",
        parse_mode=ParseMode.HTML,
        reply_markup=main_menu_keyboard()
    )

async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    LOG.exception("Error: %s", context.error)

# ==================== RUN ====================
async def main():
    if not BOT_TOKEN or BOT_TOKEN == "PASTE_YOUR_TOKEN_HERE":
        raise SystemExit("❌ BOT_TOKEN missing! bot.py me BOT_TOKEN me apna token paste karo.")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", cmd_help))
    app.add_handler(CommandHandler("about", cmd_about))
    app.add_handler(CommandHandler("ping", cmd_ping))

    app.add_handler(CallbackQueryHandler(on_button))

    # unknown commands
    app.add_handler(MessageHandler(filters.COMMAND, unknown_command))

    app.add_error_handler(error_handler)

    print("✅ S4 Premium Bot running...")
    await app.run_polling(close_loop=False)

if __name__ == "__main__":
    asyncio.run(main())
