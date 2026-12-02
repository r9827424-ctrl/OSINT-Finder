
import os
import logging
from urllib.parse import quote_plus

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام! به OSINT Finder خوش آمدی.\n\n"
        "یک نام، ایمیل، شماره یا نام کاربری عمومی بفرست "
        "تا لینک‌های جست‌وجوی عمومی را دریافت کنی.\n\n"
        "این ربات فقط لینک منابع عمومی را ارائه می‌دهد."
    )


async def search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.message.text.strip()

    if not query:
        await update.message.reply_text("لطفاً یک عبارت جست‌وجو وارد کن.")
        return

    encoded = quote_plus(query)

    links = [
        ("Google", f"https://www.google.com/search?q={encoded}"),
        ("Bing", f"https://www.bing.com/search?q={encoded}"),
        ("DuckDuckGo", f"https://duckduckgo.com/?q={encoded}"),
    ]

    result = "نتایج جست‌وجوی عمومی برای:\n"
    result += f"{query}\n\n"

    for name, url in links:
        result += f"{name}:\n{url}\n\n"

    result += "توجه: نتایج را خودت بررسی کن؛ ممکن است تطبیق‌ها اشتباه باشند."

    await update.message.reply_text(result)


def main():
    if not TOKEN:
        raise RuntimeError("TELEGRAM_BOT_TOKEN تنظیم نشده است.")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, search))

    print("OSINT Finder is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
