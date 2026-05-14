import random
import time
import random
from bot.memory import get_mood_bias

MOODS = ["neutral", "funny", "toxic", "smart"]

mood = "neutral"


# -----------------------------
# 🎭 MOOD CONTROL
# -----------------------------

def set_mood(new_mood: str, source: str = "user"):
    global mood

    old = mood

    if new_mood in MOODS:
        mood = new_mood

        print(f"[MOOD] {old} -> {mood} | by {source}")

        return True

    print(f"[MOOD FAIL] invalid: {new_mood}")
    return False


def get_mood():
    return mood


def random_mood():
    global mood

    old = mood
    mood = random.choice(MOODS)

    print(f"[MOOD RANDOM] {old} -> {mood}")


# -----------------------------
# 💬 PREFIXES (НОВОЕ)
# -----------------------------

PREFIXES = {
    "neutral": [
        "…",
        "",
        "ну",
        "ладно"
    ],
    "funny": [
        "ахах",
        "лол",
        "😂",
        "смешно, но"
    ],
    "toxic": [
        "ну это кринж",
        "💀",
        "серьёзно?",
        ""
    ],
    "smart": [
        "по сути:",
        "если подумать:",
        "логически:",
        ""
    ]
}


def get_prefix():
    """🔥 иногда возвращает префикс, иногда нет"""
    if random.randint(1, 3) != 1:  # 2/3 случаев — без префикса
        return ""

    options = PREFIXES.get(mood, [""])
    return random.choice(options)


# -----------------------------
# 🎨 STYLE
# -----------------------------

def style_text(text: str):

    prefix = get_prefix()

    # иногда вообще без префикса
    if prefix:
        text = f"{prefix} {text}"

    print(f"[STYLE] {mood} | prefix='{prefix}' | text='{text}'")

    if mood == "neutral":
        return text

    if mood == "funny":
        return random.choice([f"😂 {text}", f"{text} лол", f"ахах {text}"])

    if mood == "toxic":
        return random.choice([f"💀 {text}", f"ну и кринж: {text}", f"{text} серьёзно?"])

    if mood == "smart":
        return random.choice([f"по сути: {text}", f"если подумать: {text}", text])

    return text

def style_text(text: str, user_id: int = None):

    bias = get_mood_bias(user_id) if user_id else "neutral"

    print(f"[STYLE] mood={mood} bias={bias} text={text}")

    prefix = get_prefix()

    if prefix:
        text = f"{prefix} {text}"

    # -------------------------
    # USER BIAS OVERRIDE
    # -------------------------

    if bias == "friendly":
        return random.choice([f"😊 {text}", f"{text} ❤️", text])

    if bias == "toxic":
        return random.choice([f"💀 {text}", f"соси +: {text}", text])

    # -------------------------
    # GLOBAL MOOD
    # -------------------------

    if mood == "funny":
        return random.choice([f"😂 {text}", f"{text} лол"])

    if mood == "toxic":
        return random.choice([f"💀 {text}", f"кринж: {text}"])

    if mood == "smart":
        return f"по сути: {text}"

    return text