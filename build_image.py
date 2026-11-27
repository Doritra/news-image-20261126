"""Render the front page for Thursday 26 November 2026.

A single 1024 by 1024 PNG summing up that day's world news: three
lead cards across the top, eight sections in two columns below, and
a strip of the day's numbers at the foot. The page holds 38 stories
in total, every one reported on 26 November 2026, led by the two
tankers that hit sea mines near the Strait of Hormuz, Russia's
overnight missile and drone raid on Ukraine, and the choice of
Pablo Hernandez de Cos as the next ECB president.

All lettering is drawn by this program with Pillow from the story
lists below, so no text can come out garbled. The render is fixed:
same palette, same fonts, no clock, no randomness, no network, so
two runs in a row write byte-for-byte the same file.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

CANVAS = 1024

PAPER = (250, 248, 241)
INK = (13, 16, 22)
SOFT = (34, 37, 44)
FADED = (92, 96, 104)
HAIR = (196, 188, 168)
NAVY = (16, 32, 56)
BRASS = (214, 186, 120)
RED = (168, 32, 36)
TEAL = (14, 102, 96)
OCHRE = (150, 102, 14)
LEAD_BG = (232, 226, 208)

FONT_ROOT = "/usr/share/fonts/truetype/liberation"
REG = f"{FONT_ROOT}/LiberationSans-Regular.ttf"
BOLD = f"{FONT_ROOT}/LiberationSans-Bold.ttf"
SERIF = f"{FONT_ROOT}/LiberationSerif-Bold.ttf"


def face(path, size):
    return ImageFont.truetype(path, size)


LEADS = [
    ("TANKERS HIT MINES AT HORMUZ",
     "Iran's Revolutionary Guards say two oil tankers exploded after "
     "hitting sea mines near Oman's Khasab, on an unauthorised route "
     "across the Strait of Hormuz."),
    ("RUSSIA POUNDS UKRAINE",
     "Ballistic missiles and 113 drones hit Kyiv and Kharkiv, killing "
     "at least three; Ukraine downs 87 and its Blysk laser kills a "
     "jet drone in a combat first."),
    ("DE COS TO LEAD THE ECB",
     "Eurozone leaders pick Spain's Pablo Hernandez de Cos as the "
     "next European Central Bank president, as Spain heads into a "
     "snap election on Sunday."),
]

LEFT_SECTIONS = [
    ("EUROPE & UKRAINE", RED, [
        "NATO sends AWACS to watch Polish airspace",
        "EU leaders clash over Ukraine loan in Brussels",
        "Kushner: Putin shows no interest in ceasefire",
        "Germany warns Kyiv against widening the war",
        "Depardieu ordered to stand trial in Paris",
    ]),
    ("ASIA-PACIFIC", TEAL, [
        "Kim orders wider tactical nuclear deployment",
        "Myanmar rejects parts of ICJ genocide ruling",
        "Indonesia mine flood: 13 dead, 13 missing",
        "Bangkok oil depot blast injures seven",
        "Bank of Korea raises rates to 3.25%",
    ]),
    ("MIDDLE EAST", OCHRE, [
        "Houthi projectile hits Jazan refinery; 1 dead",
        "Kuwait drone shrapnel kills 2 Italians",
        "Israel threatens to displace 1m in Gaza",
        "Qatar and Egypt discuss Gaza truce in Cairo",
        "Iraq gives 8 French IS members life terms",
    ]),
    ("AFRICA", RED, [
        "Cairo fuel tanker fire kills at least 31",
        "Guinea-Bissau army delays elections to 2028",
        "Kenya court halts US-backed Ebola facility",
        "Zambia bans protest over term-limit push",
    ]),
]

RIGHT_SECTIONS = [
    ("AMERICAS", NAVY, [
        "US proposes tariffs up to 20% on China",
        "Storm moves Macy's parade to Saturday",
        "FedEx jet overruns Miami runway; ground stop",
        "Puerto Rico court cancels Luma power deal",
        "Colombia frees all Cartagena hostages",
    ]),
    ("ECONOMY & TECHNOLOGY", TEAL, [
        "Dow tops 50,000 for the first time",
        "World stocks rise on AI buying; US shut",
        "FCC clears SpaceX 1m satellite plan",
        "Turkey halts repo auctions; funding 39%",
    ]),
    ("SCIENCE, SPACE & HEALTH", OCHRE, [
        "Hera maps crater from NASA asteroid hit",
        "Earth above 2C for seven straight days",
        "China neutrino detector wins top prize",
    ]),
    ("SPORT & CULTURE", RED, [
        "Bears beat Lions 39-35; Eagles edge Cowboys",
        "Lille stun Bayern 2-1 in Champions League",
        "Duran Duran guitarist Andy Taylor dies, 65",
        "Coonhound Rocker wins National Dog Show",
    ]),
]

FIGURES = [
    ("113", "drones in Ukraine raid"),
    ("31", "dead in Cairo tanker fire"),
    ("50,000", "Dow closes above first"),
    ("1m", "SpaceX satellites cleared"),
    ("20%", "top new US tariff rate"),
]


def wrap(draw, text, fnt, width):
    lines, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=fnt) > width and current:
            lines.append(current)
            current = word
        else:
            current = trial
    if current:
        lines.append(current)
    return lines


def section(draw, x, y, width, heading, colour, stories):
    draw.rectangle([x, y, x + width, y + 28], fill=colour)
    draw.text((x + 10, y + 5), heading, font=face(BOLD, 18), fill=(255, 255, 255))
    y += 34
    for story in stories:
        draw.text((x + 4, y), "\u2022", font=face(BOLD, 19), fill=colour)
        draw.text((x + 22, y), story, font=face(REG, 19), fill=INK)
        y += 24
    return y + 6


def render():
    img = Image.new("RGB", (CANVAS, CANVAS), PAPER)
    draw = ImageDraw.Draw(img)

    # Masthead: the date is the biggest line on the page.
    draw.rectangle([0, 0, CANVAS, 118], fill=NAVY)
    draw.text((36, 14), "THE WORLD IN ONE DAY", font=face(BOLD, 21), fill=BRASS)
    draw.text((36, 40), "Thursday 26 November 2026", font=face(SERIF, 46), fill=(255, 255, 255))
    draw.text((36, 94), "38 stories  \u00b7  every region  \u00b7  one page",
              font=face(REG, 16), fill=(196, 208, 224))
    draw.text((830, 48), "26 NOV", font=face(SERIF, 34), fill=(255, 255, 255))
    draw.text((830, 86), "2026", font=face(BOLD, 18), fill=BRASS)

    # Lead band: first lead carries the largest headline.
    top = 130
    draw.rectangle([24, top, CANVAS - 24, top + 160], fill=LEAD_BG)
    col_w = 312
    for i, (headline, deck) in enumerate(LEADS):
        x = 40 + i * (col_w + 12)
        # Shrink a headline until it fits its own column: the first
        # lead's headline is long and must never touch the next card.
        head_size = 23 if i == 0 else 20
        while draw.textlength(headline, font=face(BOLD, head_size)) > col_w - 6 and head_size > 14:
            head_size -= 1
        draw.text((x, top + 12), headline, font=face(BOLD, head_size),
                  fill=RED if i == 0 else INK)
        body_size = 16 if i == 0 else 15
        line_h = 21 if i == 0 else 20
        by = top + 46
        for line in wrap(draw, deck, face(REG, body_size), col_w - 6)[:5]:
            draw.text((x, by), line, font=face(REG, body_size), fill=SOFT)
            by += line_h
    y = top + 172

    left_y = y
    for heading, colour, stories in LEFT_SECTIONS:
        left_y = section(draw, 24, left_y, 484, heading, colour, stories)
    right_y = y
    for heading, colour, stories in RIGHT_SECTIONS:
        right_y = section(draw, 524, right_y, 476, heading, colour, stories)

    # The day in numbers.
    ny = max(left_y, right_y) + 2
    draw.rectangle([24, ny, CANVAS - 24, ny + 58], outline=HAIR, width=2)
    draw.text((40, ny + 4), "THE DAY IN NUMBERS", font=face(BOLD, 13), fill=NAVY)
    nx = 40
    for value, label in FIGURES:
        draw.text((nx, ny + 20), value, font=face(SERIF, 20), fill=RED)
        draw.text((nx, ny + 43), label, font=face(REG, 9), fill=FADED)
        nx += 192

    draw.text((24, CANVAS - 18),
              "Sources: AP, Reuters, AFP, Al Jazeera, The Guardian and national reports of 26 Nov 2026.",
              font=face(REG, 11), fill=FADED)

    target = Path(__file__).resolve().parent / "entry.png"
    img.save(target, format="PNG", optimize=True)
    print(target, target.stat().st_size)


if __name__ == "__main__":
    render()
