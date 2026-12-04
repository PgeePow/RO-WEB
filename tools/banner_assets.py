"""Build the files the animated Dress Room banner needs from the original picture.

    python tools/banner_assets.py

Reads  docs/assets/features/dress-room-banner/banner.webp   (the original, never changed)
Writes docs/assets/features/dress-room-banner/banner-1200.webp  (smaller copy for phones)
       docs/assets/features/dress-room-banner/title-mask.png    (alpha mask of the title lettering)

The mask is cut from the picture's own colours (gold lettering, silver logo), so the
light sweep lands exactly on the letters. Its box must match "title.box" in scene.json.
"""
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

DIR = Path(__file__).resolve().parent.parent / "docs/assets/features/dress-room-banner"
BOX = (150, 90, 610, 480)  # x0, y0, x1, y1 in banner pixels; same as scene.json title.box


def band(img, lo, hi):
    return img.point(lambda p: 255 if lo <= p <= hi else 0)


def area(size, box):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rectangle((box[0] - BOX[0], box[1] - BOX[1], box[2] - BOX[0], box[3] - BOX[1]), fill=255)
    return m


def main() -> None:
    src = Image.open(DIR / "banner.webp").convert("RGB")

    small = src.resize((1200, round(1200 * src.height / src.width)), Image.LANCZOS)
    small.save(DIR / "banner-1200.webp", quality=86, method=6)

    crop = src.crop(BOX)
    h, s, v = crop.convert("HSV").split()
    deg = lambda d: int(d / 360 * 255)
    pct = lambda f: int(f * 255)
    mul = ImageChops.multiply

    gold = mul(mul(band(h, deg(15), deg(62)), band(s, pct(.22), 255)), band(v, pct(.50), 255))
    cream = mul(band(s, 0, pct(.35)), band(v, pct(.80), 255))           # pale highlights on the gold
    silver = mul(band(s, 0, pct(.30)), band(v, pct(.72), 255))          # the ValkariaRO logo

    letters = ImageChops.lighter(mul(gold, area(crop.size, (150, 185, 595, 480))),
                                 mul(cream, area(crop.size, (196, 190, 595, 470))))
    letters = letters.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))  # close small gaps
    mask = ImageChops.lighter(letters, mul(silver, area(crop.size, (165, 95, 515, 200))))
    mask = mask.filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.GaussianBlur(0.7))

    out = Image.new("RGBA", crop.size, (255, 255, 255, 0))
    out.putalpha(mask)
    out.save(DIR / "title-mask.png", optimize=True)
    print("wrote banner-1200.webp and title-mask.png in", DIR)


if __name__ == "__main__":
    main()
