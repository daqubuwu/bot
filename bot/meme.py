from PIL import Image, ImageDraw, ImageFont
import textwrap
import os


def generate_meme(image_path: str, output_path: str, text: str):
    """
    Демотиватор:
    - фото
    - чёрная рамка
    - текст снизу (ИИ генерация)
    """

    try:
        img = Image.open(image_path).convert("RGB")

        # =====================================================
        # 📐 DEMOTIVATOR LAYOUT
        # =====================================================

        border_size = 60

        canvas = Image.new(
            "RGB",
            (img.width + border_size * 2, img.height + border_size * 3),
            "black"
        )

        canvas.paste(img, (border_size, border_size))

        draw = ImageDraw.Draw(canvas)

        # =====================================================
        # 🔤 FONT
        # =====================================================

        try:
            font = ImageFont.truetype("arial.ttf", 28)
        except:
            font = ImageFont.load_default()

        # =====================================================
        # 🧠 TEXT WRAP (VERY IMPORTANT)
        # =====================================================

        wrapped = textwrap.fill(text, width=40)

        # позиция текста снизу
        text_y = img.height + border_size + 10

        # центрирование
        text_width = draw.textlength(wrapped, font=font)
        x = (canvas.width - text_width) // 2

        # =====================================================
        # ✍️ DRAW TEXT (WHITE ON BLACK)
        # =====================================================

        draw.text(
            (x, text_y),
            wrapped,
            font=font,
            fill="white"
        )

        # =====================================================
        # 💾 SAVE
        # =====================================================

        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        canvas.save(output_path)

        print("🖼 MEME CREATED:", output_path)

    except Exception as e:
        print("MEME ERROR:", e)