#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M.

Draws a single 1024x1024 PNG with nothing but the standard library:
a cake with a fresh bite taken out of it, pretending nothing happened,
while the milk carton shines a flashlight on it and every other food
on the shelf stares.  The wall clock says three.
"""

import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, rgb, alpha=1.0):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        if alpha >= 1.0:
            px[i], px[i + 1], px[i + 2] = rgb
        else:
            px[i] = int(px[i] * (1 - alpha) + rgb[0] * alpha)
            px[i + 1] = int(px[i + 1] * (1 - alpha) + rgb[1] * alpha)
            px[i + 2] = int(px[i + 2] * (1 - alpha) + rgb[2] * alpha)


def rect(x0, y0, x1, y1, rgb, alpha=1.0):
    x0, x1 = max(0, x0), min(W, x1)
    if alpha >= 1.0:
        row = bytes(rgb) * (x1 - x0)
        for y in range(max(0, y0), min(H, y1)):
            i = (y * W + x0) * 3
            px[i:i + len(row)] = row
    else:
        for y in range(max(0, y0), min(H, y1)):
            for x in range(x0, x1):
                put(x, y, rgb, alpha)


def ellipse(cx, cy, rx, ry, rgb, alpha=1.0):
    for y in range(max(0, cy - ry), min(H, cy + ry + 1)):
        t = (y - cy) / ry
        half = int(rx * math.sqrt(max(0.0, 1 - t * t)))
        if alpha >= 1.0:
            xa, xb = max(0, cx - half), min(W, cx + half + 1)
            row = bytes(rgb) * (xb - xa)
            i = (y * W + xa) * 3
            px[i:i + len(row)] = row
        else:
            for x in range(max(0, cx - half), min(W, cx + half + 1)):
                put(x, y, rgb, alpha)


def disc(cx, cy, r, rgb, alpha=1.0):
    ellipse(cx, cy, r, r, rgb, alpha)


def ring(cx, cy, r, width, rgb):
    for y in range(cy - r - width, cy + r + width + 1):
        for x in range(cx - r - width, cx + r + width + 1):
            if r - width <= math.hypot(x - cx, y - cy) <= r + width:
                put(x, y, rgb)


def thick_line(x0, y0, x1, y1, width, rgb, alpha=1.0):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = int(x0 + (x1 - x0) * s / steps)
        y = int(y0 + (y1 - y0) * s / steps)
        disc(x, y, width, rgb, alpha)


def polygon(points, rgb, alpha=1.0):
    ys = [p[1] for p in points]
    for y in range(max(0, min(ys)), min(H, max(ys) + 1)):
        nodes = []
        for i in range(len(points)):
            x0, y0 = points[i]
            x1, y1 = points[(i + 1) % len(points)]
            if (y0 <= y < y1) or (y1 <= y < y0):
                nodes.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            for x in range(max(0, int(nodes[i])), min(W, int(nodes[i + 1]) + 1)):
                put(x, y, rgb, alpha)


def rounded(x0, y0, x1, y1, r, rgb, alpha=1.0):
    rect(x0 + r, y0, x1 - r, y1, rgb, alpha)
    rect(x0, y0 + r, x1, y1 - r, rgb, alpha)
    for cx, cy in ((x0 + r, y0 + r), (x1 - r, y0 + r),
                   (x0 + r, y1 - r), (x1 - r, y1 - r)):
        disc(cx, cy, r, rgb, alpha)


def eyes(cx, cy, gap, look_x, look_y, size=17):
    """Two wide awake eyes, pupils shifted toward whatever they watch."""
    for dx in (-gap, gap):
        ellipse(cx + dx, cy, size, int(size * 1.25), (255, 255, 255))
        disc(cx + dx + look_x, cy + look_y, max(5, size // 2), (24, 24, 38))
        disc(cx + dx + look_x + 3, cy + look_y - 4, 3, (255, 255, 255))


def blend(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


# ---- the dark kitchen around the open fridge -------------------------------
rect(0, 0, W, H, (7, 10, 26))
for i in range(0, 90, 6):  # cold light spilling out onto the floor
    ellipse(512, 1010, 470 - i * 3, 90 - i, (70, 110, 160), 0.07)

# ---- fridge interior --------------------------------------------------------
for y in range(46, 978):
    t = (y - 46) / 932
    rect(78, y, 946, y + 1, blend((196, 222, 238), (104, 142, 178), t))
rect(78, 46, 116, 978, (140, 176, 205))          # left wall shade
rect(908, 46, 946, 978, (126, 162, 192))         # right wall shade
rounded(78, 46, 946, 978, 26, (0, 0, 0), 0.0)    # no-op keeps corners honest

# bulb glow at the top
for r in range(430, 0, -12):
    ellipse(512, 92, r, int(r * 0.62), (255, 226, 150), 0.032)
rounded(452, 58, 572, 104, 20, (255, 244, 200))
disc(512, 84, 17, (255, 214, 110))

# wall clock: three in the morning
disc(838, 168, 56, (250, 250, 246))
ring(838, 168, 56, 6, (40, 52, 78))
thick_line(838, 168, 838, 128, 5, (40, 52, 78))   # minute hand up
thick_line(838, 168, 876, 168, 7, (200, 60, 60))  # hour hand on three
disc(838, 168, 7, (40, 52, 78))

# shelves
for sy in (372, 676):
    rect(104, sy, 920, sy + 16, (226, 240, 248))
    rect(104, sy + 16, 920, sy + 24, (120, 158, 190))
    ellipse(512, sy + 34, 400, 16, (60, 90, 125), 0.35)

# ---- top shelf: eggs half asleep, pickles wide awake ------------------------
rounded(150, 300, 392, 374, 14, (214, 196, 168))       # egg carton
rect(150, 300, 392, 322, (196, 176, 146))
for i, ex in enumerate((196, 252, 308, 360)):
    ellipse(ex, 292, 27, 34, (252, 248, 238))
    if i % 2 == 0:  # two of them are still up
        eyes(ex, 288, 10, 4, 3, size=8)

rounded(636, 196, 764, 374, 18, (170, 216, 190), 0.55)  # pickle jar glass
rect(636, 330, 764, 374, (120, 190, 130), 0.5)         # brine
for px_ in (672, 706, 738):
    rounded(px_ - 15, 238, px_ + 15, 360, 15, (74, 148, 74))
    for by in (268, 306, 338):
        disc(px_ - 5, by, 3, (52, 116, 54))
eyes(706, 282, 13, -6, 5, size=11)                     # pickles watch the cake
rounded(628, 176, 772, 204, 10, (196, 64, 64))          # jar lid

rounded(800, 262, 892, 374, 14, (196, 52, 74), 0.85)    # jam jar
rounded(792, 240, 900, 268, 10, (240, 200, 90))
eyes(846, 312, 13, -6, 5, size=11)

# ---- middle shelf: the scene of the crime -----------------------------------
# milk carton on guard duty, flashlight in hand
polygon([(150, 676), (150, 470), (196, 414), (268, 414), (306, 470),
         (306, 676)], (248, 250, 252))
polygon([(150, 470), (196, 414), (268, 414), (306, 470)], (214, 232, 244))
rect(196, 398, 268, 420, (70, 140, 220))                # cap ridge
rect(150, 560, 306, 616, (70, 140, 220))                # label band
disc(228, 588, 20, (255, 255, 255))
eyes(228, 508, 26, 9, 4, size=16)                       # staring at the cake
thick_line(188, 476, 216, 486, 5, (24, 24, 38))         # stern brows
thick_line(268, 476, 240, 486, 5, (24, 24, 38))
ellipse(228, 548, 12, 7, (24, 24, 38))                  # flat unimpressed mouth
thick_line(300, 600, 352, 566, 11, (248, 250, 252))     # arm reaching out

# flashlight beam landing on the cake
polygon([(368, 552), (596, 470), (640, 640), (382, 588)], (255, 232, 150), 0.42)
polygon([(368, 556), (600, 506), (622, 612), (384, 584)], (255, 240, 180), 0.42)
rounded(336, 540, 386, 586, 8, (52, 60, 84))            # flashlight body
ellipse(388, 563, 10, 24, (255, 244, 190))

# the cake, caught
ellipse(612, 676, 196, 30, (70, 100, 140), 0.45)        # shadow
ellipse(612, 664, 188, 34, (240, 246, 252))             # plate
ellipse(612, 660, 150, 26, (206, 224, 238))
rect(478, 520, 746, 652, (250, 214, 150))               # sponge side
ellipse(612, 652, 134, 26, (244, 198, 128))
rect(478, 566, 746, 592, (255, 150, 170))               # jam layer
ellipse(612, 520, 134, 34, (255, 240, 246))             # frosting top
for fx in range(492, 736, 34):                          # frosting drips
    ellipse(fx, 528, 17, 22 + (fx % 3) * 6, (255, 240, 246))
for cx_, cy_ in ((540, 502), (612, 490), (684, 502)):   # cherries
    disc(cx_, cy_, 19, (214, 40, 66))
    disc(cx_ - 6, cy_ - 7, 6, (255, 170, 180))
    thick_line(cx_, cy_ - 16, cx_ + 12, cy_ - 34, 3, (90, 60, 40))

# the bite: three scallops carved out of the right side
for bx, by, br in ((766, 508, 42), (780, 562, 48), (766, 618, 42)):
    shade = blend((196, 222, 238), (104, 142, 178), (by - 46) / 932)
    for yy in range(by - br, by + br + 1):  # notch clipped to the cake body
        half = int(br * math.sqrt(max(0.0, 1 - ((yy - by) / br) ** 2)))
        rect(max(478, bx - half), yy, min(747, bx + half), yy + 1, shade)
for bx, by in ((728, 492), (722, 540), (726, 590), (734, 636)):
    disc(bx, by, 5, (226, 180, 110))                    # crumbs on the bite edge

# cake face: eyes sliding away, whistling like nothing happened
eyes(588, 606, 30, -10, -3, size=17)
ellipse(588, 640, 9, 11, (120, 70, 50))                 # innocent whistle
for sx in (520, 656):                                  # sweat drops
    polygon([(sx, 548), (sx - 9, 572), (sx + 9, 572)], (140, 200, 240))
    disc(sx, 572, 9, (140, 200, 240))

# crumb trail from the bite to the guilty fork
for cx_, cy_, cr in ((700, 668, 6), (742, 676, 5), (784, 668, 6),
                     (820, 678, 5), (852, 668, 6)):
    disc(cx_, cy_, cr, (226, 180, 110))
thick_line(792, 672, 842, 606, 7, (176, 188, 204))      # fork handle
for t in range(4):
    thick_line(828 + t * 10, 618 - t * 3, 838 + t * 10, 582 - t * 3, 4,
               (176, 188, 204))
disc(852, 596, 11, (255, 240, 246))                     # frosting on the fork

# cheese wedge, also staring
polygon([(856, 676), (856, 580), (934, 676)], (250, 196, 70))
for hx, hy, hr in ((884, 646, 12), (908, 656, 9), (878, 610, 8)):
    disc(hx, hy, hr, (232, 168, 46))
eyes(890, 630, 14, -7, 2, size=11)

# ---- bottom shelf: crisper with carrots peeking out -------------------------
rounded(150, 716, 874, 940, 20, (170, 206, 228), 0.75)
rect(150, 716, 874, 752, (226, 240, 248))
for i, cx_ in enumerate((300, 420, 540, 660)):
    polygon([(cx_ - 24, 716), (cx_ + 24, 716), (cx_, 872)], (244, 128, 52))
    for a in (-18, 0, 18):                              # carrot tops
        thick_line(cx_, 716, cx_ + a, 664, 6, (70, 168, 84))
    eyes(cx_, 752, 12, 0, -6, size=11)                  # looking up at the drama
for lx in range(220, 840, 62):                          # lettuce bed
    disc(lx, 890, 42, (96, 168, 104))
    disc(lx + 18, 868, 32, (118, 188, 122))

# condensation sparkle on the walls
for sx, sy in ((140, 180), (168, 420), (884, 430), (140, 700), (892, 180),
               (210, 130), (820, 760), (180, 830)):
    disc(sx, sy, 5, (255, 255, 255), 0.7)

# fridge door edge, swung open on the right
polygon([(946, 46), (1006, 96), (1006, 928), (946, 978)], (52, 72, 104))
rect(958, 300, 992, 470, (120, 170, 205), 0.6)
rect(958, 540, 992, 710, (120, 170, 205), 0.6)


def write_png(path):
    raw = bytearray()
    stride = W * 3
    for y in range(H):
        raw.append(0)
        raw.extend(px[y * stride:(y + 1) * stride])

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as fh:
        fh.write(png)


if __name__ == "__main__":
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_png(os.path.join(out_dir, "entry.png"))
