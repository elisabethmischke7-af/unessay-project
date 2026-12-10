import sys
from PIL import Image, ImageDraw, ImageFont
font = sys.argv[1]; out = sys.argv[2]
lines = ["Greetings San", "Francisco from", "abcdefghijklm", "nopqrstuvwxyz",
         "ABCDEFGHIJKLM", "NOPQRSTUVWXYZ", "0123456789 .,:;!?'&@()-"]
img = Image.new("RGB", (1600, 160 * len(lines) + 80), "white")
d = ImageDraw.Draw(img); f = ImageFont.truetype(font, 110)
for i, t in enumerate(lines):
    d.text((80, 60 + i * 160), t, font=f, fill=(40, 40, 40))
img.save(out)
