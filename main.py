"""Cat Crime Scene: Wordless Comedy.

Gate: /output/entry.png, PNG, 1024x1024, at most 1 MiB.
Wordless: no captions, lettering or speech bubbles anywhere.
Drawn programmatically with Pillow at 2x, downscaled for smooth edges.
"""

import math
import os

from PIL import Image, ImageDraw

S = 2


def sc(v):
    return v * S


def ellipse(d, box, **kw):
    d.ellipse([sc(x) for x in box], **kw)


def rrect(d, box, r, **kw):
    d.rounded_rectangle([sc(x) for x in box], radius=sc(r), **kw)


def line(d, pts, fill, w):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=sc(w), joint="curve")


def paw(d, cx, cy, s, fill, angle=0):
    parts = [(0, 6, 15, 12), (-15, -6, 7, 9), (-5, -12, 7, 9),
             (6, -12, 7, 9), (15, -5, 7, 9)]
    a = math.radians(angle)
    for dx, dy, rx, ry in parts:
        x = cx + (dx * math.cos(a) - dy * math.sin(a)) * s
        y = cy + (dx * math.sin(a) + dy * math.cos(a)) * s
        ellipse(d, [x - rx * s, y - ry * s, x + rx * s, y + ry * s], fill=fill)


def leaf(d, cx, cy, ang, size, fill):
    a = math.radians(ang)
    tip = (cx + size * math.cos(a), cy + size * math.sin(a))
    side = size * 0.38
    p1 = (cx + side * math.cos(a + 1.2), cy + side * math.sin(a + 1.2))
    p2 = (cx + side * math.cos(a - 1.2), cy + side * math.sin(a - 1.2))
    d.polygon([(sc(cx), sc(cy)), (sc(p1[0]), sc(p1[1])),
               (sc(tip[0]), sc(tip[1])), (sc(p2[0]), sc(p2[1]))], fill=fill)


def draw():
    img = Image.new("RGB", (sc(1024), sc(1024)), (246, 231, 205))
    d = ImageDraw.Draw(img, "RGBA")
    # warm wall + skirting, floorboards
    d.rectangle([0, 0, sc(1024), sc(640)], fill=(246, 231, 205))
    d.rectangle([0, sc(640), sc(1024), sc(1024)], fill=(205, 160, 112))
    for y in (720, 810, 905):
        line(d, [(0, y), (1024, y)], (182, 136, 90), 6)
    d.rectangle([0, sc(618), sc(1024), sc(648)], fill=(255, 250, 240))
    # window light patch + plant shelf shadow
    d.polygon([(sc(60), sc(80)), (sc(360), sc(80)), (sc(470), sc(640)),
               (sc(120), sc(640))], fill=(255, 240, 190, 90))
    rrect(d, [90, 300, 400, 332], 8, fill=(150, 105, 70))
    ellipse(d, [150, 225, 250, 305], fill=(90, 160, 95))
    ellipse(d, [240, 205, 340, 300], fill=(70, 140, 80))
    d.polygon([(sc(195), sc(290)), (sc(295), sc(290)), (sc(275), sc(305)),
               (sc(215), sc(305))], fill=(190, 100, 60))
    # empty ring on shelf where the victim used to sit
    d.arc([sc(105), sc(272), sc(185), sc(308)], 0, 360, fill=(120, 85, 55), width=sc(7))

    # ---- soil spill + scattered clumps ----
    soil = (92, 62, 40)
    ellipse(d, [90, 770, 620, 945], fill=soil)
    ellipse(d, [330, 725, 700, 880], fill=soil)
    ellipse(d, [150, 805, 480, 905], fill=(112, 78, 50))
    for cx, cy, r in [(700, 905, 20), (770, 940, 13), (80, 950, 15),
                      (640, 960, 11), (520, 945, 14)]:
        ellipse(d, [cx - r, cy - r * 0.6, cx + r, cy + r * 0.6], fill=soil)
    # chalk outline around the fallen pot (dashed white)
    for t in range(0, 360, 14):
        a1, a2 = math.radians(t), math.radians(t + 8)
        cx, cy, rx, ry = 330, 800, 300, 128
        line(d, [(cx + rx * math.cos(a1), cy + ry * math.sin(a1)),
                 (cx + rx * math.cos(a2), cy + ry * math.sin(a2))],
             (255, 255, 255), 9)
    # soil paw prints leading away to the suspect
    paw(d, 585, 955, 1.0, (60, 40, 24), -25)
    paw(d, 670, 925, 1.0, (60, 40, 24), 18)

    # ---- overturned flowerpot on its side, plant sprawled ----
    pot = (198, 102, 58)
    pot_dark = (165, 78, 42)
    # sprawled stems + leaves out of the mouth (left)
    for ang, ln in [(-165, 150), (-195, 170), (-140, 135), (-215, 120)]:
        a = math.radians(ang)
        end = (215 + ln * math.cos(a), 775 + ln * math.sin(a) * 0.55)
        line(d, [(215, 775), ((215 + end[0]) / 2, (775 + end[1]) / 2 - 18), end],
             (70, 140, 80), 13)
        leaf(d, end[0], end[1], ang, 78, (88, 168, 92))
        leaf(d, end[0], end[1], ang - 55, 58, (66, 146, 74))
    # pot body lying sideways: rim at left, base at right
    d.polygon([(sc(205), sc(665)), (sc(500), sc(715)), (sc(500), sc(855)),
               (sc(205), sc(895))], fill=pot)
    d.polygon([(sc(205), sc(665)), (sc(275), sc(678)), (sc(275), sc(885)),
               (sc(205), sc(895))], fill=pot_dark)  # rim band
    ellipse(d, [160, 650, 250, 910], fill=pot_dark)   # mouth
    ellipse(d, [178, 680, 238, 880], fill=(62, 42, 26))  # soil inside mouth
    ellipse(d, [472, 708, 528, 862], fill=pot_dark)   # base
    # crack zigzag on pot + fallen shards
    line(d, [(380, 700), (405, 755), (378, 800), (410, 855)], (120, 55, 30), 8)
    d.polygon([(sc(545), sc(880)), (sc(625), sc(905)), (sc(565), sc(935))], fill=pot)
    d.polygon([(sc(120), sc(925)), (sc(190), sc(940)), (sc(140), sc(968))], fill=pot_dark)

    # ---- the suspect: tuxedo cat, chin up, eyes closed, proud ----
    fur = (62, 62, 72)
    cream = (252, 250, 246)
    # tail wrapped neatly around, tip over soil-stained paw
    line(d, [(655, 880), (800, 935), (930, 905), (955, 810)], fur, 50)
    ellipse(d, [928, 770, 982, 830], fill=cream)
    # body sitting very upright
    ellipse(d, [610, 450, 940, 915], fill=fur)
    ellipse(d, [690, 545, 860, 905], fill=cream)  # tuxedo chest
    # front legs straight, paws together, one soil-stained
    rrect(d, [695, 745, 765, 910], 32, fill=fur)
    rrect(d, [785, 745, 855, 910], 32, fill=fur)
    ellipse(d, [685, 880, 780, 932], fill=cream)
    ellipse(d, [775, 880, 870, 932], fill=cream)
    ellipse(d, [800, 892, 858, 926], fill=(92, 62, 40))  # soil on right paw
    # ears, tall and unbothered
    d.polygon([(sc(640), sc(345)), (sc(655), sc(195)), (sc(750), sc(290))], fill=fur)
    d.polygon([(sc(910), sc(345)), (sc(895), sc(195)), (sc(800), sc(290))], fill=fur)
    d.polygon([(sc(662), sc(320)), (sc(670), sc(240)), (sc(718), sc(292))], fill=(240, 170, 180))
    d.polygon([(sc(888), sc(320)), (sc(880), sc(240)), (sc(832), sc(292))], fill=(240, 170, 180))
    # head tilted UP (chin raised)
    ellipse(d, [618, 252, 932, 565], fill=fur)
    ellipse(d, [700, 415, 850, 565], fill=cream)  # muzzle/chin
    # one guilty leaf stuck on head
    leaf(d, 800, 262, -38, 92, (88, 168, 92))
    line(d, [(800, 262), (862, 218)], (66, 146, 74), 7)
    # eyes serenely CLOSED, brows serene
    d.arc([sc(658), sc(345), sc(742), sc(425)], 15, 165, fill=cream, width=sc(13))
    d.arc([sc(808), sc(345), sc(892), sc(425)], 15, 165, fill=cream, width=sc(13))
    # nose + smug little smile, chin high
    d.polygon([(sc(760), sc(452)), (sc(790), sc(452)), (sc(775), sc(472))], fill=(232, 110, 130))
    d.arc([sc(725), sc(455), sc(778), sc(515)], 20, 130, fill=(120, 80, 70), width=sc(8))
    d.arc([sc(772), sc(455), sc(825), sc(515)], 50, 160, fill=(120, 80, 70), width=sc(8))
    # whiskers fanned proudly
    for dy in (-18, 2, 22):
        line(d, [(685, 465 + dy), (565, 448 + dy * 2)], (255, 255, 255), 6)
        line(d, [(865, 465 + dy), (985, 448 + dy * 2)], (255, 255, 255), 6)
    ellipse(d, [638, 445, 695, 482], fill=(250, 180, 165, 150))
    ellipse(d, [855, 445, 912, 482], fill=(250, 180, 165, 150))

    # ---- hazard tape across bottom-left corner (stripes, no text) ----
    tape = Image.new("RGBA", (sc(560), sc(64)), (250, 200, 40, 255))
    td = ImageDraw.Draw(tape)
    for x in range(-64, 560, 96):
        td.polygon([(sc(x), sc(64)), (sc(x + 48), 0), (sc(x + 96), 0),
                    (sc(x + 48), sc(64))], fill=(40, 40, 40, 255))
    tape = tape.rotate(14, expand=True, resample=Image.BILINEAR)
    img.paste(tape, (sc(-70), sc(905)), tape)

    return img.resize((1024, 1024), Image.LANCZOS)


def main() -> None:
    out = os.environ.get("ENTRY_OUT", "/output/entry.png")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    img = draw()
    assert img.size == (1024, 1024)
    img.save(out, "PNG", optimize=True)
    size = os.path.getsize(out)
    assert size <= 1024 * 1024, size
    print(f"wrote {out}: 1024x1024 PNG, {size} bytes")


if __name__ == "__main__":
    main()

# Creative note: chalk outline + hazard tape + leaf on head + soil paw
# prints tell the whole crime; closed eyes and raised chin deny it.
