import argparse
from PIL import Image, ImageDraw, ImageFont
import random

def get_dimensions(platform):
    if platform == "youtube":
        return 2560, 1440
    else:
        return 1500, 500

def create_background(width, height):
    color1 = (random.randint(0,255), random.randint(0,255), random.randint(0,255))
    color2 = (0,0,0)
    image = Image.new("RGB", (width, height), color1)
    return image

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--platform")
    parser.add_argument("--theme")
    parser.add_argument("--style")
    parser.add_argument("--colors")
    parser.add_argument("--text")
    parser.add_argument("--output")
    args = parser.parse_args()

    width, height = get_dimensions(args.platform)
    image = create_background(width, height)

    draw = ImageDraw.Draw(image)

    try:
        font = ImageFont.truetype("arial.ttf", int(height/10))
    except:
        font = ImageFont.load_default()

    text = args.text if args.text else args.theme
    text_width, text_height = draw.textsize(text, font=font)

    x = (width - text_width) / 2
    y = (height - text_height) / 2

    draw.text((x,y), text, font=font, fill="white")

    image.save(args.output)

if __name__ == "__main__":
    main()

