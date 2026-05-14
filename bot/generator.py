import markovify
from bot.storage import load_text
from bot.personality import style_text
import random

model = None

SEED = """
привет как дела что ты делаешь
я не знаю что происходит
это странная ситуация но ладно
ахахах смешно конечно
бот учится на сообщениях
почему ты молчишь
что происходит здесь
лол капец жесть
интересно что будет дальше
давай поговорим
всё нормально вроде
"""


def build_model():
    global model

    text = load_text()

    if not text or len(text) < 20:
        text = SEED
    else:
        text = text + "\n" + SEED

    try:
        model = markovify.NewlineText(text, state_size=2)
        print("MODEL BUILT")
    except Exception as e:
        print("MODEL ERROR:", e)
        model = markovify.NewlineText(SEED, state_size=2)


def generate(user_id=None, context=None):
    global model

    if model is None:
        build_model()

    context_text = ""

    if context:
        context_text = "\n".join(context[-5:])  # последние 5 сообщений

    for _ in range(50):
        s = model.make_sentence(tries=50)

        if s:
            # 🧠 иногда добавляем контекст в ответ
            if context_text and random.randint(1, 3) == 1:
                return style_text(f"{s} (контекст: {context[-1]})", user_id)

            return style_text(s, user_id)

    return style_text("...", user_id)