import random
from telegram import ReactionTypeEmoji

REACTIONS = {
    "funny": ["😂", "🤣", "🔥"],
    "toxic": ["💀", "😈", "🤡"],
    "sad": ["😢", "🥲", "💔"],
    "angry": ["😡", "🔥", "💢"],
    "neutral": ["👍", "👀", "🤔"]
}


async def maybe_react(context, message, sentiment="neutral"):
    try:
        # шанс реакции зависит от эмоции
        chance = {
            "funny": 2,
            "toxic": 2,
            "sad": 3,
            "angry": 1,
            "neutral": 4
        }.get(sentiment, 4)

        if random.randint(1, chance) != 1:
            return

        emoji = random.choice(REACTIONS.get(sentiment, ["👍"]))

        await context.bot.set_message_reaction(
            chat_id=message.chat.id,
            message_id=message.message_id,
            reaction=[ReactionTypeEmoji(emoji=emoji)]
        )

        print(f"[REACTION] {sentiment} -> {emoji}")

    except Exception as e:
        print("REACTION ERROR:", e)