"""Rebuild the GitHub profile artwork with Pillow and a sibling awesome-workbuddy clone."""

import sys
from pathlib import Path
from random import Random

from PIL import Image, ImageDraw


def draw_profile():
    dest = Path(__file__).resolve().parent
    art_dir = dest.parent / "awesome-workbuddy"
    if not (art_dir / "artwork.py").is_file():
        raise SystemExit(
            "Clone https://github.com/isbenny/awesome-workbuddy alongside this repository first."
        )
    sys.path.insert(0, str(art_dir))
    from artwork import avatar, landscape, png

    im = Image.new("RGB", (490, 136), "#222142")
    im.paste(landscape(), (-50, 0))
    p = ImageDraw.Draw(im)
    light = "#fff8de"
    gold = "#ffcb67"

    def rect(x, y, w, h, c):
        p.rectangle((x, y, x + w - 1, y + h - 1), fill=c)

    def point(x, y, c):
        p.point((x, y), c)

    rng = Random(291)
    for x in range(275):
        for y in range(112):
            mix = max(0, min(1, (x - 198 + y * 0.04) / 78))
            mix = mix * mix * (3 - 2 * mix)
            if 0 < mix < 1:
                mix = round(16 * mix + (x % 2 + y % 2 - 1) * 0.35) / 16
            start = (39, 37, 74)
            end = im.getpixel((x, y))
            point(
                x, y, tuple(round(a * (1 - mix) + b * mix) for a, b in zip(start, end))
            )
    for j in range(66):
        x = rng.randrange(7, 250)
        y = rng.randrange(4, 90)
        point(x, y, "#9288c4")
    for x, y in [(11, 52), (186, 19), (219, 64), (94, 10), (248, 29), (206, 8)]:
        rect(x - 2, y, 5, 1, light)
        rect(x, y - 2, 1, 5, light)
    # promenade
    rect(0, 104, 490, 32, "#211e40")
    rect(0, 104, 490, 2, "#ffb777")
    rect(0, 106, 490, 3, "#88518c")
    for x in range(0, 490, 21):
        rect(x, 109, 1, 3, "#855490")
    for x in range(-12, 490, 48):
        rect(x, 120, 26, 2, "#a487bf")
    for _ in range(100):
        x = rng.randrange(0, 490)
        y = rng.randrange(111, 135)
        rect(x, y, rng.randint(1, 5), 1, rng.choice(["#393364", "#49406a"]))
    for x in range(415, 490, 18):
        rect(x, 107, 9, 1, gold)
    glyphs = {
        k: [int(x, 16) for x in v.split()]
        for k, v in {
            "A": "e 11 11 1f 11 11 11",
            "B": "1e 11 11 1e 11 11 1e",
            "C": "f 10 10 10 10 10 f",
            "D": "1e 11 11 11 11 11 1e",
            "E": "1f 10 10 1e 10 10 1f",
            "F": "1f 10 10 1e 10 10 10",
            "G": "f 10 10 17 11 11 f",
            "H": "11 11 11 1f 11 11 11",
            "I": "1f 4 4 4 4 4 1f",
            "J": "7 2 2 2 2 12 c",
            "K": "11 12 14 18 14 12 11",
            "L": "10 10 10 10 10 10 1f",
            "M": "11 1b 15 15 11 11 11",
            "N": "11 19 19 15 13 13 11",
            "O": "e 11 11 11 11 11 e",
            "P": "1e 11 11 1e 10 10 10",
            "R": "1e 11 11 1e 14 12 11",
            "S": "f 10 10 e 1 1 1e",
            "T": "1f 4 4 4 4 4 4",
            "U": "11 11 11 11 11 11 e",
            "V": "11 11 11 11 11 a 4",
            "W": "11 11 11 15 15 15 a",
            "X": "11 11 a 4 a 11 11",
            "Y": "11 11 a 4 4 4 4",
            "0": "e 11 13 15 19 11 e",
            "1": "4 c 4 4 4 4 e",
            "2": "e 11 1 2 4 8 1f",
            "4": "2 6 a 12 1f 2 2",
            "5": "1f 10 10 1e 1 1 1e",
            "9": "e 11 11 f 1 2 c",
            "+": "0 4 4 1f 4 4 0",
            "/": "1 1 2 4 8 10 10",
            ".": "0 0 0 0 0 6 6",
            " ": "0 0 0 0 0 0 0",
        }.items()
    }

    def word(x, y, string, scale, color):
        for j, g in enumerate(string):
            for r, bits in enumerate(glyphs[g]):
                for u in range(5):
                    if bits & (16 >> u):
                        rect(
                            x + (j * 6 + u) * scale, y + r * scale, scale, scale, color
                        )

    def sprite(x, y, rows, k, pal):
        for r, row in enumerate(rows.split()):
            for i, ch in enumerate(row):
                if ch in pal:
                    rect(x + i * k, y + r * k, k, k, pal[ch])

    for i in range(3):
        sprite(
            22 + i * 13,
            16,
            ".xx.xx. xxxxxxx xxxxxxx .xxxxx. ..xxx.. ...x...",
            1,
            {"x": ["#ff8469", "#ffb065", "#ffcf75"][i]},
        )
    word(66, 16, "PLAYER 01", 1, "#ded6ff")
    word(24, 36, "BENNY", 6, "#191835")
    word(22, 33, "BENNY", 6, "#a079cd")
    word(22, 29, "BENNY", 6, light)
    word(22, 85, "AGENTS", 2, "#8cf3f4")
    word(102, 85, "+", 2, "#f5b6a1")
    word(122, 85, "42.195 KM", 2, gold)
    # a sprinter in a white cap, teal singlet and orange racing shoes
    sprite(
        255,
        28,
        """
...........ddddd....
..........dwwwwwd...
.........dwwwsswwdd.
.........dddddddddd.
.........dhhhhhfd...
.........dhffdfdd...
..........dffffd....
..........ddffd.....
........dddtwtd.....
.......dfftwwttd.dd.
......dffdtwtttdffd.
.....dffdttttftfffd.
.....dfdttttddfffd..
......ddtttttdddd...
.......dttttd.......
......ddddddd.......
......dpppppdddd....
.....dpppppppppfd...
.....dpppddppdfffd..
.dd.dfffddddd.dffd..
drrdfffdd.....dffd..
drrfffd.......dffd..
dssddd........drrdd.
.dwd..........drrrrd
..d...........dwwwwd
...............dddd.
 """,
        3,
        {
            "d": "#201c3e",
            "w": light,
            "s": "#bdbafa",
            "f": "#ffb078",
            "h": "#513661",
            "t": "#30d3c8",
            "p": "#5651a2",
            "r": "#ff633d",
        },
    )
    for x, y, n in [
        (228, 76, 21),
        (238, 80, 9),
        (221, 72, 19),
        (245, 84, 12),
        (232, 91, 10),
    ]:
        rect(x, y, n, 1, "#ffdf9c")
    rect(290, 109, 30, 2, "#171934")
    for x in range(446, 481, 6):
        for y in range(110, 136, 6):
            if ((x - 446) // 6 + (y - 110) // 6) % 2 == 0:
                rect(x, y, 6, 6, "#c9c5fa")
    for x in [212, 218]:
        rect(x, 114, 2, 3, "#ffb777")
    (dest / "benny-run.png").write_bytes(
        png(im.resize((1470, 408), Image.Resampling.NEAREST))
    )
    for i, key in [(2, "build"), (6, "lab"), (1, "run")]:
        (dest / (key + ".png")).write_bytes(png(avatar(i), 96))


if __name__ == "__main__":
    draw_profile()
