import json

from bot.memory import relation
from bot.facts import facts_db
from bot.context import chat_memory


# -------------------------
# ❤️ RELATION
# -------------------------

def reset_relation(user_id: int):
    relation[user_id] = 0
    print(f"[CMD] relation reset -> {user_id}")


def get_relation(user_id: int):
    return relation.get(user_id, 0)


# -------------------------
# 🧠 FACTS
# -------------------------

def clear_facts(user_id: int):
    facts_db[user_id] = []
    print(f"[CMD] facts cleared -> {user_id}")


def get_facts(user_id: int):
    return facts_db.get(user_id, [])


# -------------------------
# 💬 CONTEXT
# -------------------------

def clear_context(chat_id: int):
    chat_memory[chat_id] = []
    print(f"[CMD] context cleared -> {chat_id}")


def get_context(chat_id: int):
    return list(chat_memory.get(chat_id, []))


# -------------------------
# 📊 DEBUG DUMP
# -------------------------

def debug_dump(user_id: int, chat_id: int):
    return {
        "relation": get_relation(user_id),
        "facts": get_facts(user_id),
        "context": get_context(chat_id),
    }

def reset_all(user_id: int, chat_id: int):
    relation[user_id] = 0
    facts_db[user_id] = []
    chat_memory[chat_id] = []
    print(f"[CMD] FULL RESET -> user:{user_id} chat:{chat_id}")