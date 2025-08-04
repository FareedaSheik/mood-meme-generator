import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import random
import json
import os

# Load captions from local JSON
with open("mood_captions.json", "r") as f:
    mood_data = json.load(f)

st.set_page_config(page_title="Mood Meme Generator 😂", layout="centered")
st.title("😂 AI Meme Generator Based on Your Mood")

MEME_FOLDER = "meme_templates"
TARGET_WIDTH = 600  # Resize images to this width

mood = st.selectbox("How are you feeling today?", list(mood_data.keys()))

if st.button("Generate Meme"):
    meme_path = os.path.join(MEME_FOLDER, f"{mood}.jpg")
    if not os.path.exists(meme_path):
        st.error("Meme image missing for this mood!")
        st.stop()

    caption = random.choice(mood_data[mood])

    # Open and resize image keeping aspect ratio
    img = Image.open(meme_path)
    wpercent = (TARGET_WIDTH / float(img.size[0]))
    hsize = int((float(img.size[1]) * float(wpercent)))
    img = img.resize((TARGET_WIDTH, hsize), Image.LANCZOS)

    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("arial.ttf", 28)
    except:
        font = ImageFont.load_default()

    # Wrap and center caption text
    def draw_wrapped_text(draw, text, font, width, y_start):
        words = text.split()
        lines = []
        line = ""
        for word in words:
            test_line = line + word + " "
            if draw.textlength(test_line, font=font) <= width - 40:
                line = test_line
            else:
                lines.append(line.strip())
                line = word + " "
        lines.append(line.strip())

        y = y_start
        for line in lines:
            line_width = draw.textlength(line, font=font)
            x = (width - line_width) // 2
            draw.text((x, y), line, font=font, fill="white", stroke_width=2, stroke_fill="black")
            y += font.size + 8

    # Calculate y position so text is at bottom with padding
    lines_count = len(caption) // 40 + 1
    y_pos = img.height - (lines_count * (28 + 8)) - 20
    draw_wrapped_text(draw, caption, font, img.width, y_pos)

    st.image(img, caption="Here's your mood meme!")

    img.save("output_meme.jpg")
    with open("output_meme.jpg", "rb") as f:
        st.download_button("Download Meme", f, file_name="mood_meme.jpg")
