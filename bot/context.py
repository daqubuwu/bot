from collections import deque

# chat_id -> последние сообщения
chat_memory = {}

MAX_LEN = 10


def add_to_context(chat_id: int, text: str):
    if chat_id not in chat_memory:
        chat_memory[chat_id] = deque(maxlen=MAX_LEN)

    chat_memory[chat_id].append(text)


def get_context(chat_id: int):
    return list(chat_memory.get(chat_id, []))


def add_to_context(chat_id: int, text: str):

    if len(text) < 2:
        return

    if text.lower() in ["а", "аа", "ааа"]:
        return

    ...