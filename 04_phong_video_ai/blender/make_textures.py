"""Generate crisp illustrated Roblox-style face decals + stone wall/floor textures via Pillow."""
import random
from pathlib import Path
from PIL import Image, ImageDraw

TEX_DIR = Path(r"C:\Project\Công ty AI Agent của Nam\04_phong_video_ai\blender\textures")
TEX_DIR.mkdir(parents=True, exist_ok=True)


def make_face(filename, skin_rgb, mood="smug", beard=False, glasses=False):
    img = Image.new("RGB", (512, 512), skin_rgb)
    d = ImageDraw.Draw(img)
    blk = (18, 18, 22)
    wht = (252, 252, 252)

    if beard:
        d.rounded_rectangle([85, 290, 427, 470], radius=95, fill=(92, 56, 26))
        d.ellipse([160, 275, 352, 390], fill=skin_rgb)

    # Big expressive cartoon eyes (white sclera + thick black outline + pupils)
    for cx in (185, 327):
        d.ellipse([cx - 52, 185, cx + 52, 285], fill=wht, outline=blk, width=10)
        px = cx + (12 if mood == "smug" else 0)
        d.ellipse([px - 22, 212, px + 22, 268], fill=blk)
        d.ellipse([px - 12, 220, px - 2, 232], fill=wht)

    if mood == "smug":
        # Heavy eyelids + skeptical brows
        d.rectangle([125, 175, 245, 212], fill=skin_rgb)
        d.rectangle([267, 175, 387, 212], fill=skin_rgb)
        d.line([(132, 208), (238, 215)], fill=blk, width=12)
        d.line([(274, 215), (380, 204)], fill=blk, width=12)
        d.arc([205, 305, 312, 375], start=195, end=345, fill=blk, width=10)
    elif mood == "happy":
        d.arc([135, 150, 235, 210], start=195, end=345, fill=blk, width=11)
        d.arc([277, 150, 377, 210], start=195, end=345, fill=blk, width=11)
        d.arc([185, 290, 327, 390], start=15, end=165, fill=blk, width=11)
    elif mood == "shock":
        d.arc([135, 130, 235, 190], start=190, end=350, fill=blk, width=11)
        d.arc([277, 130, 377, 190], start=190, end=350, fill=blk, width=11)
        d.ellipse([222, 318, 290, 392], fill=(60, 18, 22), outline=blk, width=10)

    if glasses:
        for cx in (185, 327):
            d.ellipse([cx - 66, 168, cx + 66, 298], outline=(20, 24, 34), width=14)
        d.line([(251, 232), (261, 232)], fill=(20, 24, 34), width=14)

    img.save(TEX_DIR / filename)


def make_stone_wall():
    rng = random.Random(42)
    img = Image.new("RGB", (1024, 1024), (48, 56, 72))
    d = ImageDraw.Draw(img)
    rows = 12
    rh = 1024 // rows
    for r in range(rows):
        y0 = r * rh + 4
        y1 = (r + 1) * rh - 4
        x = -rng.randint(0, 60)
        while x < 1024:
            bw = rng.randint(95, 175)
            tone = rng.randint(86, 132)
            col = (tone - 8, tone + 2, tone + 20)
            d.rounded_rectangle([x + 4, y0, x + bw - 4, y1], radius=10, fill=col, outline=(38, 44, 58), width=4)
            # Subtle highlight
            d.line([(x + 12, y0 + 6), (x + bw - 12, y0 + 6)], fill=(min(255, col[0] + 22), min(255, col[1] + 22), min(255, col[2] + 22)), width=3)
            x += bw
    img.save(TEX_DIR / "stone_wall.png")


def make_cobble_floor():
    rng = random.Random(7)
    img = Image.new("RGB", (1024, 1024), (92, 82, 62))
    d = ImageDraw.Draw(img)
    for r in range(10):
        y0 = r * 102 + 5
        y1 = (r + 1) * 102 - 5
        x = -rng.randint(0, 50)
        while x < 1024:
            bw = rng.randint(95, 165)
            base = rng.randint(155, 206)
            col = (base, int(base * 0.88), int(base * 0.58))
            d.rounded_rectangle([x + 5, y0, x + bw - 5, y1], radius=16, fill=col, outline=(72, 62, 46), width=5)
            x += bw
    img.save(TEX_DIR / "cobble_floor.png")


if __name__ == "__main__":
    make_face("face_bo.png", (245, 202, 166), mood="smug", beard=False)
    make_face("face_bap.png", (248, 210, 174), mood="happy", beard=False)
    make_face("face_tido.png", (246, 204, 168), mood="shock", beard=False)
    make_face("face_binkinh.png", (246, 208, 176), mood="happy", glasses=True)
    make_stone_wall()
    make_cobble_floor()
    print("OK textures saved to", TEX_DIR)
