from collections import defaultdict
import re

# user_id -> list of facts
facts_db = defaultdict(list)


def add_fact(user_id: int, text: str):
    """
    вытаскиваем простые факты из сообщений
    """

    text = text.lower()

    patterns = [
        r"я (.*)",
        r"мне (\d+)",
        r"я из (.*)",
        r"я люблю (.*)",
        r"я ненавижу (.*)"
    ]

    for p in patterns:
        match = re.search(p, text)
        if match:
            fact = match.group(0)

            if fact not in facts_db[user_id]:
                facts_db[user_id].append(fact)
                print(f"[FACT] {user_id} -> {fact}")


def get_facts(user_id: int):
    return facts_db[user_id]