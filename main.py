import os
import logging
from dotenv import load_dotenv
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    CallbackQueryHandler,
    filters,
)

from bot.handlers import handle_message, handle_callback

logging.basicConfig(level=logging.WARNING)

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    print("NO TOKEN")
    exit()

print("🔥 BOT STARTING...")


def main():

    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.PHOTO, handle_message))
    app.add_handler(MessageHandler(filters.TEXT, handle_message))
    app.add_handler(CallbackQueryHandler(handle_callback))

    print("BOT RUNNING")

    # 💣 ВАЖНО: БЕЗ asyncio.run
    app.run_polling()


if __name__ == "__main__":
    main()