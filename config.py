import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

CHAT_FILE = "data/chat.txt"

ADMIN_ID = 1297223554