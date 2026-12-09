"""產生 icon-180.png（iPad 主畫面圖示）。用法：python3 tools/make_icon.py"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

SIZE = 180
img = Image.new("RGB", (SIZE, SIZE), "#fff8ec")
d = ImageDraw.Draw(img)
# 四色方塊對應四個分類
for (x, y), c in zip([(18, 18), (96, 18), (18, 96), (96, 96)],
                     ["#e4572e", "#2a7de1", "#2e9e6b", "#8a4fd1"]):
    d.rounded_rectangle([x, y, x + 66, y + 66], radius=16, fill=c)
font = ImageFont.truetype("/System/Library/Fonts/STHeiti Medium.ttc", 40)
for (x, y), ch in zip([(18, 18), (96, 18), (18, 96), (96, 96)], "國英讀玩"):
    d.text((x + 33, y + 33), ch, font=font, fill="#fff", anchor="mm")
img.save(Path(__file__).parent.parent / "icon-180.png")
