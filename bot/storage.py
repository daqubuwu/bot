import os

CHAT_FILE = os.path.join(os.path.dirname(__file__), "..", "chat.txt")


def save_message(text: str):
    try:
        text = text.strip()

        if len(text) < 2:
            return
        if text.startswith("/"):
            return

        with open(CHAT_FILE, "a", encoding="utf-8") as f:
            f.write(text.replace("\n", " ") + "\n")

    except Exception as e:
        print("SAVE ERROR:", e)


def load_text():
    try:
        if not os.path.exists(CHAT_FILE):
            return ""

        with open(CHAT_FILE, "r", encoding="utf-8") as f:
            return f.read()

    except Exception as e:
        print("LOAD ERROR:", e)
        return ""