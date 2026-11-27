"""Render the front page of THE WORLD TODAY for Friday, 27 November 2026.

Deterministic: no randomness, no clock, no network. Every value is fixed,
so two runs produce byte-identical PNGs.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

CREAM = (247, 242, 231)
NAVY = (20, 38, 76)
RED = (176, 42, 48)
GOLD = (212, 160, 40)
LIGHT_BLUE = (140, 185, 220)
INK = (30, 30, 30)
GREY = (110, 110, 110)
STRIP_BG = (220, 232, 245)
WHITE = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    words = text.split()
    lines = []
    cur = ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, color, max_width, line_h):
    lines = wrap(draw, text, fnt, max_width)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += line_h
    return y


def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------------
    d.rectangle([0, 0, W, 96], fill=NAVY)
    d.text((32, 22), "THE WORLD TODAY",
           font=font(SERIF, 52), fill=WHITE)
    f_day = font(SANS_BOLD, 24)
    f_date = font(SANS_BOLD, 20)
    d.text((W - 32 - d.textlength("FRIDAY", font=f_day), 20),
           "FRIDAY", font=f_day, fill=WHITE)
    d.text((W - 32 - d.textlength("27 NOVEMBER 2026", font=f_date), 52),
           "27 NOVEMBER 2026", font=f_date, fill=WHITE)
    d.rectangle([0, 96, W, 100], fill=RED)

    # ---- Lead story (left) ----------------------------------------------
    x0 = 32
    y = 122
    d.text((x0, y), "LEAD · GULF", font=font(SANS_BOLD, 20), fill=RED)
    y += 34
    f_head = font(SERIF, 42)
    d.text((x0, y), "Gulf attacks send Brent", font=f_head, fill=INK)
    y += 52
    d.text((x0, y), "past $96 a barrel", font=f_head, fill=INK)
    y += 60
    lead_body = ("Yemen's Houthis said they hit Saudi Arabia's Ras Tanura "
                 "refinery, the kingdom's largest, on Wednesday; Riyadh "
                 "said it shot down four drones over the site. On "
                 "Thursday Iran said two tankers hit mines in the Strait "
                 "of Hormuz and caught fire. Brent settled at $96.57.")
    y = draw_wrapped(d, x0, y, lead_body, font(SANS, 20), INK, 600, 28)

    # ---- Lead graphic (right): Brent price bars on navy panel -----------
    px0, py0, px1, py1 = 668, 122, 992, 388
    d.rectangle([px0, py0, px1, py1], fill=NAVY)
    d.text((px0 + 20, py0 + 14), "BRENT CRUDE, $ A BARREL",
           font=font(SANS_BOLD, 18), fill=WHITE)
    bars = [
        ("WED", 94.61, "+3.5%", RED),
        ("THU", 96.57, "+1.2%", GOLD),
    ]
    # Horizontal bars from a $90 baseline so the move is visible.
    base = 90.0
    top = 100.0
    by = py0 + 56
    f_lab = font(SANS_BOLD, 16)
    f_val = font(SANS_BOLD, 16)
    for label, price, change, color in bars:
        d.text((px0 + 20, by), label, font=f_lab, fill=WHITE)
        val = f"${price:.2f}  {change}"
        d.text((px1 - 20 - d.textlength(val, font=f_val), by),
               val, font=f_val, fill=WHITE)
        by += 26
        bar_w = int(264 * (price - base) / (top - base))
        d.rectangle([px0 + 20, by, px0 + 20 + bar_w, by + 20], fill=color)
        by += 56
    d.line([px0 + 20, py0 + 226, px1 - 20, py0 + 226],
           fill=(90, 110, 150), width=1)
    d.text((px0 + 20, py0 + 236), "OPEC+ meets Sunday on 2027 output",
           font=font(SANS, 15), fill=WHITE)
    d.text((px0, py1 + 10), "Brent settlements, Reuters",
           font=font(SANS, 15), fill=GREY)

    # ---- Divider ----------------------------------------------------------
    d.line([32, 452, 992, 452], fill=(190, 180, 160), width=2)

    # ---- Middle stories ---------------------------------------------------
    mid_y = 472
    col_w = 464
    f_kick = font(SANS_BOLD, 17)
    f_mid_head = font(SERIF, 27)
    f_mid_body = font(SANS, 18)

    # Left: Ukraine
    mx = 32
    d.text((mx, mid_y), "UKRAINE · WAR", font=f_kick, fill=RED)
    d.text((mx, mid_y + 28), "Zelenskyy warns of new", font=f_mid_head, fill=INK)
    d.text((mx, mid_y + 64), "mass strike on grid", font=f_mid_head, fill=INK)
    draw_wrapped(d, mx, mid_y + 106,
                 "President Zelenskyy said on Thursday that Russia is "
                 "completing preparations for a massive strike on energy, "
                 "logistics and critical services, as crews restore power "
                 "in six regions after ballistic missiles and 113 drones "
                 "overnight.",
                 f_mid_body, INK, col_w, 25)

    # Right: Netanyahu
    mx = 528
    d.text((mx, mid_y), "ISRAEL · TRIAL", font=f_kick, fill=RED)
    d.text((mx, mid_y + 28), "Judges urge bribery", font=f_mid_head, fill=INK)
    d.text((mx, mid_y + 64), "charge be dropped", font=f_mid_head, fill=INK)
    draw_wrapped(d, mx, mid_y + 106,
                 "Judges in Prime Minister Netanyahu's corruption trial "
                 "recommended on Wednesday that prosecutors drop the only "
                 "bribery charge, saying a conviction was unlikely. No "
                 "charges have been dismissed.",
                 f_mid_body, INK, col_w, 25)

    d.line([32, 700, 992, 700], fill=(190, 180, 160), width=2)

    # ---- Britain strip ------------------------------------------------------
    sy0, sy1 = 720, 828
    d.rectangle([32, sy0, 992, sy1], fill=STRIP_BG)
    d.rectangle([32, sy0, 44, sy1], fill=RED)
    d.text((64, sy0 + 10), "BRITAIN · THURSDAY",
           font=font(SANS_BOLD, 17), fill=RED)
    d.text((64, sy0 + 34), "UK net migration falls to 77,000",
           font=font(SERIF, 27), fill=INK)
    draw_wrapped(d, 64, sy0 + 72,
                 "The lowest since 1997 outside the pandemic, the ONS "
                 "said: 77,000 in the year to June, down from 204,000 "
                 "and 92% below the 944,000 peak.",
                 font(SANS, 18), INK, 900, 24)

    # ---- Ticker band ------------------------------------------------------
    ty0, ty1 = 856, 940
    d.rectangle([0, ty0, W, ty1], fill=NAVY)
    ticker = ("Trump urges Putin to pull back · Two Italians killed by "
              "Iranian drone in Kuwait · Poundland in administration, "
              "11,000 jobs at risk · Thanksgiving storm cancels 350+ "
              "flights · Depardieu to stand trial · N. Korea halts aid "
              "to Russia")
    draw_wrapped(d, 32, ty0 + 8, ticker, font(SANS_BOLD, 19), WHITE, 960, 26)

    # ---- Footer -----------------------------------------------------------
    d.text((32, 962),
           "Stories verified against Reuters, AP, ONS and Zotpaper "
           "· Friday, 27 November 2026",
           font=font(SANS, 15), fill=GREY)

    return img


if __name__ == "__main__":
    build().save("entry.png")
