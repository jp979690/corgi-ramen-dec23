#!/usr/bin/env python3
"""One picture: a corgi astronaut slurping ramen in zero gravity.

Drawn with Pillow only, no text: a cheerful corgi in a white suit
and glass helmet floats beside a round window over Earth, holding
chopsticks while ramen noodles escape upward in zero gravity and
one noodle strand reaches its mouth. Second pass enlarged the
helmet and moved the cup lower so corgi, cup and Earth all read
at thumbnail size.
"""
import math
import os
import random

from PIL import Image, ImageDraw

W = H = 1024
img = Image.new("RGB", (W, H), (16, 22, 52))          # deep space
d = ImageDraw.Draw(img, "RGBA")
random.seed(23)
for _ in range(140):                                   # stars
    x, y = random.randrange(W), random.randrange(H)
    r = random.choice([2, 2, 3, 4])
    d.ellipse([x, y, x + r, y + r], fill=(255, 252, 220, 220))

# --- round window over Earth, right side ---
d.ellipse([560, 60, 1010, 510], fill=(30, 90, 190),
          outline=(190, 200, 215), width=26)
d.ellipse([640, 300, 900, 520], fill=(70, 175, 110))  # land
d.ellipse([600, 120, 800, 300], fill=(70, 175, 110))
for cx, cy, s in [(700, 200, 90), (860, 360, 110), (660, 420, 80)]:
    d.ellipse([cx - s, cy - s // 3, cx + s, cy + s // 3],
              fill=(255, 255, 255, 215))               # clouds
d.ellipse([560, 60, 1010, 510], outline=(120, 135, 155), width=6)
for a in range(0, 360, 45):                            # window bolts
    x = 785 + 225 * math.cos(math.radians(a))
    y = 285 + 225 * math.sin(math.radians(a))
    d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=(150, 160, 175))

# --- corgi body in a white suit, floating left of centre ---
d.ellipse([150, 560, 560, 930], fill=(245, 246, 250),
          outline=(170, 180, 195), width=6)            # suit torso
d.rounded_rectangle([270, 660, 450, 810], 26, fill=(225, 232, 242),
                    outline=(150, 165, 185), width=5)  # chest pack
for i, col in enumerate([(230, 70, 60), (70, 170, 90), (70, 120, 230)]):
    x = 305 + i * 52
    d.ellipse([x, 700, x + 34, 734], fill=col)        # buttons
d.rectangle([300, 760, 425, 782], fill=(90, 200, 230))
# short legs kicking in zero gravity, orange boots
d.line([(250, 900), (170, 990)], fill=(245, 246, 250), width=72)
d.line([(470, 900), (580, 975)], fill=(245, 246, 250), width=72)
d.ellipse([105, 955, 235, 1020], fill=(245, 140, 40))
d.ellipse([545, 940, 680, 1005], fill=(245, 140, 40))
# tail poking out of the suit
d.ellipse([120, 760, 215, 845], fill=(235, 150, 70))

# --- head inside a big glass helmet ---
d.ellipse([120, 120, 600, 600], fill=(190, 225, 250, 70),
          outline=(210, 225, 240), width=14)
d.polygon([(215, 300), (255, 130), (345, 255)], fill=(235, 150, 70))
d.polygon([(505, 300), (465, 130), (375, 255)], fill=(235, 150, 70))
d.polygon([(240, 285), (262, 185), (320, 255)], fill=(250, 200, 170))
d.polygon([(480, 285), (458, 185), (400, 255)], fill=(250, 200, 170))
d.ellipse([195, 240, 525, 560], fill=(240, 165, 85))   # corgi head
d.ellipse([270, 380, 450, 560], fill=(255, 246, 235))  # white muzzle
d.ellipse([325, 415, 395, 465], fill=(45, 35, 40))     # nose
d.arc([300, 440, 420, 540], 15, 165, fill=(120, 70, 50), width=8)
d.ellipse([255, 330, 305, 385], fill=(40, 32, 36))     # eyes, happy
d.ellipse([415, 330, 465, 385], fill=(40, 32, 36))
d.ellipse([270, 340, 288, 358], fill=(255, 255, 255))
d.ellipse([430, 340, 448, 358], fill=(255, 255, 255))
d.ellipse([215, 420, 285, 465], fill=(250, 170, 150, 170))  # blush
d.ellipse([435, 420, 505, 465], fill=(250, 170, 150, 170))
d.arc([160, 150, 420, 420], 130, 215, fill=(255, 255, 255, 200),
      width=16)                                        # helmet shine

# --- ramen cup in the left paw, chopsticks in the right ---
d.line([(520, 700), (700, 640)], fill=(245, 246, 250), width=64)
d.ellipse([655, 600, 745, 680], fill=(240, 165, 85))   # right paw
d.line([(700, 630), (830, 470)], fill=(150, 95, 55), width=13)
d.line([(725, 650), (870, 510)], fill=(150, 95, 55), width=13)
d.polygon([(120, 700), (360, 700), (325, 880), (155, 880)],
          fill=(235, 70, 60))                          # cup
d.ellipse([110, 665, 370, 725], fill=(250, 215, 140))  # broth surface
d.polygon([(120, 760), (360, 760), (348, 820), (132, 820)],
          fill=(255, 255, 255))
d.ellipse([205, 770, 275, 815], fill=(235, 70, 60))    # cup badge
d.ellipse([95, 690, 185, 770], fill=(240, 165, 85))    # left paw on cup
# noodles escaping upward, one strand reaching the mouth
for x0, sway in [(180, -40), (240, 30), (300, -25)]:
    pts = [(x0 + sway * math.sin(t / 55.0), 680 - t)
           for t in range(0, 230, 14)]
    d.line(pts, fill=(250, 220, 150), width=11)
pts = [(360 + 55 * math.sin(t / 60.0), 505 + t)
       for t in range(0, 185, 14)]
d.line(pts, fill=(250, 220, 150), width=12)            # slurp strand
for cx, cy in [(150, 400), (330, 360), (430, 640), (120, 600)]:
    d.ellipse([cx, cy, cx + 34, cy + 34], fill=(250, 220, 150, 235))
    d.ellipse([cx + 8, cy + 8, cx + 26, cy + 26],
              fill=(235, 180, 90, 235))                # floating noodle
for cx, cy in [(520, 250), (90, 250), (620, 780)]:     # broth droplets
    d.ellipse([cx, cy, cx + 22, cy + 30], fill=(250, 190, 90, 230))

# Revision pass: helmet, cup and Earth read at thumbnail size;
# the joke is the escaping noodles, so they stay big and pale.
os.makedirs("/output", exist_ok=True)
img.save("/output/entry.png")
print("wrote /output/entry.png", img.size)  # 1024x1024, under the cap

# Revision 2026-12-23: viewed the render; helmet, cup, chopsticks
# and Earth window all read at thumbnail size, so only the
# escaping noodles stay as the joke. No text anywhere in frame.
