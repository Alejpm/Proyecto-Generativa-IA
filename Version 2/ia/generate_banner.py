import argparse
import torch
from diffusers import StableDiffusionPipeline
from PIL import ImageDraw, ImageFont

MODEL_ID = "runwayml/stable-diffusion-v1-5"

def get_dimensions(platform):
    if platform == "youtube":
        return 2560, 1440
    elif platform == "x":
        return 1500, 500
    else:
        return 1024, 1024

def build_prompt(theme, style, colors, platform):
    return f"""
Professional {platform} banner about {theme}.
Style: {style}.
Color palette: {colors}.
High detail, cinematic lighting,
centered composition,
clean layout,
digital art,
no watermark.
"""

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--platform")
    parser.add_argument("--theme")
    parser.add_argument("--style")
    parser.add_argument("--colors")
    parser.add_argument("--text")
    parser.add_argument("--output")

    args = parser.parse_args()

    final_width, final_height = get_dimensions(args.platform)

    # Generación segura
    gen_width = 768
    gen_height = 768

    prompt = build_prompt(args.theme, args.style, args.colors, args.platform)

    print("Cargando modelo...")

    pipe = StableDiffusionPipeline.from_pretrained(
        MODEL_ID,
        torch_dtype=torch.float16
    )

    pipe = pipe.to("cuda")

    print("Generando imagen...")

    image = pipe(
        prompt,
        width=gen_width,
        height=gen_height,
        num_inference_steps=20
    ).images[0]

    print("Redimensionando...")

    image = image.resize((final_width, final_height))

    if args.text:
        draw = ImageDraw.Draw(image)
        try:
            font = ImageFont.truetype("arial.ttf", int(final_height/8))
        except:
            font = ImageFont.load_default()

        bbox = draw.textbbox((0,0), args.text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]

        x = (final_width - text_width) / 2
        y = (final_height - text_height) / 2

        # Sombra
        draw.text((x+3, y+3), args.text, font=font, fill="black")
        draw.text((x, y), args.text, font=font, fill="white")


    image.save(args.output)
    print("Imagen guardada en:", args.output)

if __name__ == "__main__":
    main()

