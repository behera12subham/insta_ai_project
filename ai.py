from PIL import Image, ImageDraw, ImageFont
import os
import random

def generate_thumbnail(caption: str, output_path: str = "backend/outputs/next_post.png"):
    """Mock colorful Instagram-like thumbnail generator."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Create gradient background (Instagram-like)
    img = Image.new("RGB", (1080, 1080), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)

    for i in range(1080):
        r = int(255 - (i / 1080) * 100)   # red fades
        g = int(50 + (i / 1080) * 150)    # green rises
        b = int(150 + (i / 1080) * 100)   # blue rises
        draw.line([(0, i), (1080, i)], fill=(r, g, b))

    # Add caption text
    try:
        font = ImageFont.truetype("arial.ttf", 64)  # Bigger font
    except:
        font = ImageFont.load_default()

    # Word wrap if caption is too long
    lines = []
    words = caption.split(" ")
    line = ""
    for word in words:
        if draw.textlength(line + word, font=font) < 900:
            line += word + " "
        else:
            lines.append(line)
            line = word + " "
    lines.append(line)

    # Center text vertically
    y = 400
    for line in lines:
        w = draw.textlength(line, font=font)
        draw.text(
            ((1080 - w) // 2, y),
            line,
            fill="white",
            font=font,
            stroke_width=2,
            stroke_fill="black"
        )
        y += 80

    # Save file
    img.save(output_path)
    return {"thumbnail": output_path}


def recommend_post(data):
    """Very simple mock recommender for Instagram post."""
    if not data:
        return {"error": "No data found. Please collect data first."}

    captions = [
        "Boost your day with positivity! 🌟",
        "Consistency is the key to growth 📈",
        "Engage with your audience 💬",
        "Try something new today 🚀"
    ]

    hashtags = [
        "#motivation #growth #socialmedia",
        "#instagood #engagement #content",
        "#dailyinspiration #creativity",
        "#trending #viral #reels"
    ]

    return {
        "caption": random.choice(captions),
        "hashtags": random.choice(hashtags),
        "justification": "Based on recent engagement trends, this type of post can improve interaction."
    }
