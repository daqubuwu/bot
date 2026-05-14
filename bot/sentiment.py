def detect_sentiment(text: str):
    t = text.lower()

    # 😂 юмор
    if any(w in t for w in ["ахах", "лол", "😂", "хаха", "lmao"]):
        return "funny"

    # 💀 токсичность
    if any(w in t for w in ["идиот", "тупой", "кринж", "дурак", "бред"]):
        return "toxic"

    # 😢 грусть
    if any(w in t for w in ["грустно", "плохо", "один", "устал", "депресс"]):
        return "sad"

    # 🔥 агрессия
    if text.isupper() or any(w in t for w in ["бля", "сука", "заеб"]):
        return "angry"

    return "neutral"