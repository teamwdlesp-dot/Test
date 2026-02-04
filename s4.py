import asyncio
import logging
from datetime import datetime

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.constants import ParseMode, ChatAction
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler,
    ContextTypes, MessageHandler, filters
)

# -------------------- TOKEN (HARDCODE) --------------------
BOT_TOKEN = "7034670758:AAFKjvbhhx6OB7sW0aHZ3hJSFD_YOOvKAic"   # <-- yaha apna token paste karo

# -------------------- CONFIG --------------------
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
LOG = logging.getLogger("S4-PremiumBot")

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
<b>Style:</b> Premium UI + Fast Navigation

<b>✨ S4 Mode ON ✨</b>
"""

# -------------------- HANDLERS --------------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    name = user.first_name if user and user.first_name else "Player"

    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action=ChatAction.TYPING)
    await asyncio.sleep(0.6)

    await update.message.reply_text(
        premium_welcome(name),
        parse_mode=ParseMode.HTML,
        reply_markup=main_menu_keyboard(),
        disable_web_page_preview=True
    )

async def cmd_help(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action=ChatAction.TYPING)
    await asyncio.sleep(0.3)
    await update.message.reply_text(help_text(), parse_mode=ParseMode.HTML, reply_markup=main_menu_keyboard())

async def cmd_about(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action=ChatAction.TYPING)
    await asyncio.sleep(0.3)
    await update.message.reply_text(about_text(), parse_mode=ParseMode.HTML, reply_markup=main_menu_keyboard())

async def cmd_ping(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    t0 = datetime.now()
    msg = await update.message.reply_text("⚡ Checking ping...")
    t1 = datetime.now()
    ms = int((t1 - t0).total_seconds() * 1000)

    await asyncio.sleep(0.2)
    await msg.edit_text(
        f"<b>✅ PONG!</b>\n<b>Speed:</b> {ms} ms ⚡",
        parse_mode=ParseMode.HTML,
        reply_markup=main_menu_keyboard()
    )

async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    await context.bot.send_chat_action(chat_id=query.message.chat_id, action=ChatAction.TYPING)
    await asyncio.sleep(0.25)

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

    await query.message.edit_text(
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

# -------------------- RUN --------------------
async def main():
    if not BOT_TOKEN or BOT_TOKEN == "PASTE_YOUR_TOKEN_HERE":
        raise SystemExit("❌ BOT_TOKEN missing! bot.py me BOT_TOKEN me apna token paste karo.")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", cmd_help))
    app.add_handler(CommandHandler("about", cmd_about))
    app.add_handler(CommandHandler("ping", cmd_ping))
    app.add_handler(CallbackQueryHandler(on_button))
    app.add_handler(MessageHandler(filters.COMMAND, unknown_command))
    app.add_error_handler(error_handler)

    print("✅ S4 Premium Bot running...")
    await app.run_polling(close_loop=False)

if __name__ == "__main__":
    asyncio.run(main())
