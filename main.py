#!/usr/bin/env python3
"""Deny Everything: The Golden Retriever Sofa Cushion Contest.

Draws one square editorial cartoon with Pillow primitives only:
a golden retriever sitting proudly in the middle of a sofa cushion
that has clearly exploded, wearing the calm of a dog certain that
nothing happened. Writes /output/entry.png (1024x1024).
"""

import os

from PIL import Image, ImageDraw

W = H = 1024

# Limited, punchy palette.
INK = (33, 48, 59)          # confident outline navy
WALL = (255, 243, 214)      # warm cream
FLOOR = (222, 160, 102)     # wood
FLOOR_LINE = (196, 128, 74)
RUG = (176, 62, 62)         # brick red
SOFA = (20, 107, 107)       # deep teal
SOFA_LIGHT = (31, 138, 138)
SOFA_DARK = (14, 82, 86)
CUSHION = (228, 87, 46)     # exploded cushion: burnt orange
CUSHION_DARK = (190, 62, 30)
FLUFF = (255, 255, 255)
FLUFF_SHADE = (214, 226, 235)
GOLD = (232, 163, 61)       # retriever coat
GOLD_DARK = (198, 123, 36)  # ears / shading
CREAM = (252, 231, 196)     # muzzle / chest
NOSE = (43, 36, 38)
PINK = (240, 130, 140)


def cloud(d, cx, cy, r, outline=INK, width=5):
    """One puff of cushion stuffing: overlapping white blobs."""
    blobs = [
        (0.0, 0.0, 1.0),
        (-0.75, 0.25, 0.68),
        (0.75, 0.22, 0.72),
        (-0.38, -0.45, 0.62),
        (0.42, -0.48, 0.66),
        (0.0, 0.42, 0.7),
    ]
    for dx, dy, s in blobs:
        x, y, rr = cx + dx * r, cy + dy * r, r * s
        d.ellipse([x - rr, y - rr * 0.82, x + rr, y + rr * 0.82],
                  fill=FLUFF, outline=outline, width=width)
    # a couple of stuffing curls
    d.arc([cx - r * 0.45, cy - r * 0.35, cx + r * 0.1, cy + r * 0.25],
          start=300, end=140, fill=FLUFF_SHADE, width=5)
    d.arc([cx + r * 0.05, cy - r * 0.1, cx + r * 0.6, cy + r * 0.5],
          start=320, end=160, fill=FLUFF_SHADE, width=5)


def fluff_bit(d, cx, cy, r):
    """Small drifting bit of fluff in the air."""
    for dx, dy, s in [(-0.62, 0.18, 0.66), (0.62, 0.15, 0.7), (0.0, -0.3, 0.82)]:
        x, y, rr = cx + dx * r, cy + dy * r, r * s
        d.ellipse([x - rr, y - rr * 0.8, x + rr, y + rr * 0.8],
                  fill=FLUFF, outline=INK, width=4)


def draw():
    img = Image.new("RGB", (W, H), WALL)
    d = ImageDraw.Draw(img)

    # --- room -------------------------------------------------------
    d.rectangle([0, 724, W, H], fill=FLOOR)
    for x in range(-200, W + 200, 170):
        d.line([x, 724, x - 90, H], fill=FLOOR_LINE, width=6)
    d.line([0, 724, W, 724], fill=INK, width=7)

    # crooked picture frame on the wall (collateral damage)
    frame = [(96, 96), (300, 72), (316, 252), (112, 276)]
    d.polygon(frame, fill=(255, 255, 255), outline=INK, width=9)
    d.polygon([(126, 122), (274, 104), (284, 228), (138, 248)],
              fill=(168, 216, 234), outline=INK, width=5)
    d.ellipse([196, 128, 244, 176], fill=(255, 205, 66), outline=INK, width=5)
    d.polygon([(138, 248), (200, 176), (252, 232), (284, 200), (284, 228)],
              fill=(96, 168, 96), outline=INK, width=5)

    # rug
    d.ellipse([70, 828, 954, 1010], fill=RUG, outline=INK, width=8)
    d.ellipse([150, 862, 874, 982], outline=(240, 200, 150), width=7)

    # --- sofa -------------------------------------------------------
    # back
    d.rounded_rectangle([118, 292, 906, 668], radius=64,
                        fill=SOFA, outline=INK, width=10)
    # back cushions
    d.rounded_rectangle([158, 332, 498, 622], radius=48,
                        fill=SOFA_LIGHT, outline=INK, width=8)
    d.rounded_rectangle([526, 332, 866, 622], radius=48,
                        fill=SOFA_LIGHT, outline=INK, width=8)
    for bx, by in [(328, 478), (696, 478)]:
        d.ellipse([bx - 13, by - 13, bx + 13, by + 13],
                  fill=SOFA_DARK, outline=INK, width=5)
    # seat base
    d.rounded_rectangle([104, 606, 920, 830], radius=44,
                        fill=SOFA, outline=INK, width=10)
    # intact side seat cushions
    d.rounded_rectangle([196, 612, 392, 742], radius=36,
                        fill=SOFA_LIGHT, outline=INK, width=8)
    d.rounded_rectangle([632, 612, 828, 742], radius=36,
                        fill=SOFA_LIGHT, outline=INK, width=8)
    # armrests
    d.rounded_rectangle([66, 462, 216, 844], radius=58,
                        fill=SOFA_DARK, outline=INK, width=10)
    d.rounded_rectangle([808, 462, 958, 844], radius=58,
                        fill=SOFA_DARK, outline=INK, width=10)
    d.ellipse([92, 486, 192, 556], fill=SOFA, outline=INK, width=7)
    d.ellipse([834, 486, 934, 556], fill=SOFA, outline=INK, width=7)
    # legs
    for lx in (150, 838):
        d.polygon([(lx, 836), (lx + 44, 836), (lx + 36, 892), (lx + 8, 892)],
                  fill=(120, 76, 44), outline=INK, width=7)

    # --- the exploded cushion --------------------------------------
    # torn cushion body in the middle of the seat, wide enough that its
    # wrecked front face reads around and beneath the dog
    cushion = [(308, 648), (396, 606), (512, 628), (630, 606), (718, 648),
               (736, 768), (676, 832), (512, 812), (350, 832), (290, 768)]
    d.polygon(cushion, fill=CUSHION, outline=INK, width=9)
    # gaping dark hole the stuffing burst out of
    hole = [(380, 664), (452, 628), (512, 654), (576, 628), (648, 664),
            (614, 720), (548, 696), (512, 724), (474, 696), (412, 720)]
    d.polygon(hole, fill=(92, 34, 22), outline=INK, width=7)
    # torn fabric flaps peeling back, sticking out past the dog
    d.polygon([(308, 648), (396, 606), (372, 716), (272, 756), (290, 768)],
              fill=CUSHION_DARK, outline=INK, width=7)
    d.polygon([(718, 648), (630, 606), (656, 716), (756, 756), (736, 768)],
              fill=CUSHION_DARK, outline=INK, width=7)
    d.polygon([(352, 824), (448, 786), (512, 818), (578, 786), (676, 824),
               (616, 856), (512, 838), (410, 856)],
              fill=CUSHION_DARK, outline=INK, width=7)
    # burst seam: jagged stitch line ripped across the front face,
    # low enough to stay visible below the dog's paws
    seam = [(318, 786), (378, 762), (432, 790), (486, 764), (540, 792),
            (594, 764), (648, 790), (706, 766)]
    d.line(seam, fill=INK, width=9, joint="curve")
    for sx, sy in seam[1:-1]:
        d.line([sx - 10, sy - 16, sx + 10, sy + 16], fill=(255, 220, 160), width=7)

    # stuffing erupting behind / beside the dog
    cloud(d, 338, 596, 74)
    cloud(d, 690, 592, 78)
    cloud(d, 404, 528, 54)
    cloud(d, 626, 524, 56)
    cloud(d, 512, 636, 66)

    # --- the dog ----------------------------------------------------
    # feathered tail curling out to the right, full of fluff
    d.polygon([(612, 700), (724, 640), (806, 664), (788, 736),
               (700, 772), (622, 756)],
              fill=GOLD, outline=INK, width=9)
    d.polygon([(724, 640), (806, 664), (788, 736), (736, 712)],
              fill=CREAM, outline=INK, width=7)

    # sitting body, upright and proud
    d.polygon([(428, 452), (596, 452), (648, 640), (660, 756),
               (364, 756), (376, 640)],
              fill=GOLD, outline=INK, width=10)
    # cream chest
    d.polygon([(462, 478), (562, 478), (596, 640), (580, 744),
               (444, 744), (428, 640)],
              fill=CREAM, outline=INK, width=7)
    # haunches
    d.ellipse([330, 636, 478, 786], fill=GOLD, outline=INK, width=9)
    d.ellipse([548, 636, 696, 786], fill=GOLD, outline=INK, width=9)
    # hind paws planted wide in the wreckage
    d.ellipse([316, 738, 452, 800], fill=GOLD, outline=INK, width=8)
    d.ellipse([574, 738, 710, 800], fill=GOLD, outline=INK, width=8)
    for px in (356, 394, 616, 654):
        d.line([px, 758, px, 788], fill=INK, width=6)
    # front legs, straight as pillars of innocence
    d.rounded_rectangle([442, 596, 502, 782], radius=28,
                        fill=GOLD, outline=INK, width=8)
    d.rounded_rectangle([522, 596, 582, 782], radius=28,
                        fill=GOLD, outline=INK, width=8)
    d.ellipse([430, 752, 516, 806], fill=GOLD, outline=INK, width=8)
    d.ellipse([508, 752, 594, 806], fill=GOLD, outline=INK, width=8)
    for px in (460, 488, 540, 568):
        d.line([px, 772, px, 798], fill=INK, width=6)

    # floppy ears (behind the head)
    d.polygon([(424, 268), (356, 300), (344, 452), (392, 512),
               (448, 470), (452, 340)],
              fill=GOLD_DARK, outline=INK, width=9)
    d.polygon([(600, 268), (668, 300), (680, 452), (632, 512),
               (576, 470), (572, 340)],
              fill=GOLD_DARK, outline=INK, width=9)

    # head held high
    d.ellipse([392, 216, 632, 478], fill=GOLD, outline=INK, width=10)
    # forehead tuft
    d.polygon([(472, 232), (500, 182), (524, 226), (552, 190), (560, 244),
               (512, 224)],
              fill=GOLD, outline=INK, width=7)

    # long retriever muzzle
    d.ellipse([436, 356, 588, 478], fill=CREAM, outline=INK, width=8)
    # nose
    d.ellipse([476, 364, 548, 416], fill=NOSE, outline=INK, width=6)
    d.ellipse([492, 374, 520, 392], fill=(255, 255, 255))
    # smug little smile, one corner lifted
    d.line([512, 414, 512, 438], fill=INK, width=7)
    d.arc([458, 402, 516, 462], start=20, end=105, fill=INK, width=8)
    d.arc([508, 398, 572, 458], start=35, end=140, fill=INK, width=8)
    # tongue tip, unbothered
    d.polygon([(522, 448), (556, 442), (554, 482), (530, 486)],
              fill=PINK, outline=INK, width=6)

    # half-closed, sideways-glancing eyes: saw nothing
    for ex in (462, 562):
        d.ellipse([ex - 26, 300, ex + 26, 344], fill=(255, 255, 255),
                  outline=INK, width=7)
        d.ellipse([ex + 2, 308, ex + 24, 336], fill=NOSE)  # pupils slid aside
        d.chord([ex - 26, 300, ex + 26, 344], start=180, end=360,
                fill=GOLD, outline=INK, width=6)           # heavy lids
    # raised innocent brows
    d.arc([428, 262, 500, 306], start=195, end=330, fill=INK, width=9)
    d.arc([528, 262, 600, 306], start=210, end=345, fill=INK, width=9)
    # cheek blush of pure innocence
    d.ellipse([404, 386, 452, 416], fill=(246, 178, 128))
    d.ellipse([572, 386, 620, 416], fill=(246, 178, 128))

    # --- fluff absolutely everywhere --------------------------------
    cloud(d, 512, 196, 40)          # perched on his head
    cloud(d, 386, 470, 36)          # stuck to an ear
    cloud(d, 268, 668, 56)          # left seat cushion
    cloud(d, 764, 660, 58)          # right seat cushion
    cloud(d, 150, 520, 44)          # left armrest
    cloud(d, 884, 516, 46)          # right armrest
    cloud(d, 236, 806, 62)          # spilling off the sofa
    cloud(d, 800, 812, 64)
    cloud(d, 512, 884, 40)          # drift at his feet, clear of the seam
    cloud(d, 168, 918, 66)          # floor drifts
    cloud(d, 392, 946, 54)
    cloud(d, 656, 940, 60)
    cloud(d, 868, 922, 62)
    # still falling through the air
    for fx, fy, fr in [(252, 300, 26), (778, 262, 30), (880, 380, 24),
                       (160, 410, 22), (660, 150, 24), (350, 140, 20),
                       (920, 620, 22), (104, 640, 20)]:
        fluff_bit(d, fx, fy, fr)

    return img


def main():
    out = "/output/entry.png"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    draw().save(out, format="PNG")


if __name__ == "__main__":
    main()
