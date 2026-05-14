import random
import os

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes

from config import ADMIN_ID

from bot.users import get_users, register_user
from bot.storage import save_message
from bot.sentiment import detect_sentiment
from bot.reactions import maybe_react
from bot.personality import set_mood, get_mood
from bot.generator import generate

from bot.facts import add_fact, get_facts
from bot.context import add_to_context, get_context
from bot.memory import add_positive, add_negative

from bot.meme import generate_meme

from bot.commands import (
    reset_relation,
    get_relation,
    clear_facts,
    clear_context,
    debug_dump,
    reset_all
)


# =========================================================
# 🔐 ADMIN CHECK
# =========================================================

def is_admin(user_id: int):
    return user_id == ADMIN_ID


# =========================================================
# 💬 MAIN HANDLER
# =========================================================

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if not update.message:
        return

    user_id = update.effective_user.id
    chat_id = update.effective_chat.id
    text = update.message.text or ""

    text = text.strip()

    # 👤 register user (SAFE)
    try:
        register_user(user_id, update.effective_user.first_name or str(user_id))
    except Exception as e:
        print("REGISTER ERROR:", e)

    print(f"➡️ HANDLER: {text} | user: {user_id}")

    # =====================================================
    # 📸 PHOTO HANDLER + MEME ENGINE
    # =====================================================

    if update.message.photo:
        text = update.message.text.strip() if update.message.text else ""

        try:
            photo = update.message.photo[-1]
            file = await context.bot.get_file(photo.file_id)

            os.makedirs("media/photos", exist_ok=True)
            os.makedirs("media/memes", exist_ok=True)

            photo_path = f"media/photos/{user_id}_{photo.file_unique_id}.jpg"
            await file.download_to_drive(photo_path)

            print("📸 PHOTO SAVED:", photo_path)

            # 🎲 chance meme
            if random.randint(1, 8) == 1:

                context_msgs = get_context(chat_id)

                try:
                    caption = generate(user_id=user_id, context=context_msgs)
                except Exception as e:
                    print("GEN ERROR:", e)
                    caption = "..."

                meme_path = f"media/memes/meme_{user_id}_{photo.file_unique_id}.jpg"

                try:
                    generate_meme(photo_path, meme_path, caption)
                except Exception as e:
                    print("MEME ERROR:", e)
                    return

                await update.message.reply_photo(
                    photo=open(meme_path, "rb"),
                    caption=caption
                )

        except Exception as e:
            print("PHOTO ERROR:", e)

        return

    # =====================================================
    # 💬 COMMANDS
    # =====================================================

    if text == "/id":
        await update.message.reply_text(f"🆔 {user_id}")
        return

    if text == "/mode":
        await update.message.reply_text(f"🎭 {get_mood()}")
        return

    if text.startswith("/mode "):
        set_mood(text.split(" ", 1)[1])
        await update.message.reply_text(f"🎭 mood -> {get_mood()}")
        return

    if text == "/status":
        await update.message.reply_text(f"🤖 alive\n🎭 {get_mood()}")
        return

    # =====================================================
    # 🔐 ADMIN PANEL
    # =====================================================

    if text.startswith("/panel"):

        if not is_admin(user_id):
            await update.message.reply_text("⛔ no access")
            return

        users = get_users()

        if not users:
            await update.message.reply_text("no users yet")
            return

        keyboard = []

        for uid, name in users.items():
            keyboard.append([
                InlineKeyboardButton(f"👤 {name}", callback_data=f"user_{uid}")
            ])

        await update.message.reply_text(
            "🧠 ADMIN PANEL",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

        print("🧠 PANEL OPENED")
        return

    if text == "/reset_all" and is_admin(user_id):
        reset_all(user_id, chat_id)
        await update.message.reply_text("💣 reset done")
        return

    # =====================================================
    # 💾 MEMORY
    # =====================================================

    save_message(text)
    add_to_context(chat_id, text)

    context_msgs = get_context(chat_id)

    add_fact(user_id, text)
    facts = get_facts(user_id)

    sentiment = detect_sentiment(text)
    print("🧠 SENTIMENT:", sentiment)

    low = text.lower()

    if any(w in low for w in ["спасибо", "круто", "ахах", "лол"]):
        add_positive(user_id, 1)

    if any(w in low for w in ["идиот", "тупой", "кринж", "бред"]):
        add_negative(user_id, 1)

    # =====================================================
    # 😂 REACTIONS
    # =====================================================

    try:
        await maybe_react(context, update.message, sentiment)
    except Exception as e:
        print("REACTION ERROR:", e)

    # =====================================================
    # 💬 GENERATION
    # =====================================================

    try:
        chance_map = {
            "funny": 2,
            "toxic": 3,
            "sad": 2,
            "angry": 2,
            "neutral": 3
        }

        chance = chance_map.get(sentiment, 3)

        if random.randint(1, chance) == 1:

            try:
                answer = generate(user_id=user_id, context=context_msgs)
            except Exception as e:
                print("GEN ERROR:", e)
                answer = "..."

            if facts and random.randint(1, 4) == 1:
                answer += " (я это помню)"

            await update.message.reply_text(answer)

    except Exception as e:
        print("GEN ERROR (outer):", e)
        


# =========================================================
# 🧠 CALLBACK HANDLER
# =========================================================

async def handle_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("🔥 CALLBACK TRIGGERED:", update.callback_query.data)

    query = update.callback_query

    try:
        await query.answer()
        data = query.data

        print("🧠 CALLBACK:", data)

        # =====================================================
        # 👤 USER PANEL
        # =====================================================

        if data.startswith("user_"):

            uid = int(data.split("_")[1])

            keyboard = [
                [InlineKeyboardButton("🧠 Facts", callback_data=f"facts_{uid}")],
                [InlineKeyboardButton("❤️ Relation", callback_data=f"rel_{uid}")],
                [InlineKeyboardButton("💣 Reset", callback_data=f"reset_{uid}")],
                [InlineKeyboardButton("🎭 Meme", callback_data=f"meme_{uid}")],
                [InlineKeyboardButton("🎭 Mood", callback_data=f"mood_{uid}")]
            ]

            await query.message.reply_text(
                f"👤 USER PANEL: {uid}",
                reply_markup=InlineKeyboardMarkup(keyboard)
            )

        # =====================================================
        # 🧠 FACTS
        # =====================================================

        elif data.startswith("facts_"):
            uid = int(data.split("_")[1])
            facts = get_facts(uid)
            await query.message.reply_text("\n".join(facts) if facts else "no facts")

        # =====================================================
        # ❤️ RELATION
        # =====================================================

        elif data.startswith("rel_"):
            uid = int(data.split("_")[1])
            await query.message.reply_text(f"❤️ {get_relation(uid)}")

        # =====================================================
        # 💣 RESET
        # =====================================================

        elif data.startswith("reset_"):
            uid = int(data.split("_")[1])
            reset_relation(uid)
            await query.message.reply_text("💣 reset done")

        # =====================================================
        # 🎭 MEME
        # =====================================================

        elif data.startswith("meme_"):
            uid = int(data.split("_")[1])

            photos = [f for f in os.listdir("media/photos") if f.endswith(".jpg")]

            if not photos:
                await query.message.reply_text("📸 no photos")
                return

            photo = random.choice(photos)
            photo_path = os.path.join("media/photos", photo)

            try:
                caption = generate(user_id=uid)
                out = f"media/memes/meme_{uid}.jpg"

                generate_meme(photo_path, out, caption)

                await query.message.reply_photo(photo=open(out, "rb"), caption=caption)

            except Exception as e:
                print("MEME ERROR:", e)
                await query.message.reply_text("💣 meme error")

        # =====================================================
        # 🎭 MOOD MENU
        # =====================================================

        elif data.startswith("mood_"):
            uid = int(data.split("_")[1])

            keyboard = [
                [InlineKeyboardButton("🙂 friendly", callback_data=f"setmood_friendly_{uid}")],
                [InlineKeyboardButton("🤖 neutral", callback_data=f"setmood_neutral_{uid}")],
                [InlineKeyboardButton("💀 toxic", callback_data=f"setmood_toxic_{uid}")],
                [InlineKeyboardButton("😢 sad", callback_data=f"setmood_sad_{uid}")],
                [InlineKeyboardButton("😂 funny", callback_data=f"setmood_funny_{uid}")]
            ]

            await query.message.reply_text(
                "🎭 SELECT MOOD",
                reply_markup=InlineKeyboardMarkup(keyboard)
            )

        # =====================================================
        # 🎭 APPLY MOOD
        # =====================================================

        elif data.startswith("setmood_"):

            parts = data.split("_")
            mood = parts[1]
            uid = int(parts[2])

            set_mood(mood)

            await query.message.reply_text(
                f"🎭 MOOD SET: {mood}"
            )

    except Exception as e:
        print("CALLBACK ERROR:", e)

        try:
            await query.answer("error", show_alert=True)
        except:
            pass