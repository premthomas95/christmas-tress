from PIL import Image, ImageDraw, ImageFont
import random, sys
random.seed(25)

W, H = 1400, 1750
img = Image.new("RGB", (W, H), (10, 14, 26))
d = ImageDraw.Draw(img)
mono = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
monob = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
f_code = ImageFont.truetype(mono, 34)
f_tree = ImageFont.truetype(monob, 30)
f_star = ImageFont.truetype(monob, 44)

for _ in range(220):
    x, y = random.randrange(W), random.randrange(H)
    r = random.choice([2, 2, 3])
    d.ellipse([x, y, x + r, y + r], fill=(70, 85, 115))

def text(x, y, s, font, color):
    d.text((x, y), s, font=font, fill=color)
    return x + d.textlength(s, font=font)

PURPLE=(198,140,255); BLUE=(110,190,255); ORANGE=(255,170,110); WHITE=(235,240,250)
GREEN=(110,230,150); PINK=(255,130,180); YELLOW=(255,215,110); CYAN=(110,230,230)

who = sys.argv[1] if len(sys.argv) > 1 else "team"
rows = [
    "*Michel*",
    "+Mauricio+*+",
    "*Jorge@Adam*Arshdeep*Prem*",
    "+Roger*Dani+Mitch*",
    "*L1@L2*Automation+Team*",
    "+code*coffee@alarms*deploy*+*",
    "*Merry+Christmas*to@the*whole+team*",
    "+health*happiness@blessings*always*+",
]

x = 90; y = 70
x = text(x, y, "def ", f_code, PURPLE); x = text(x, y, "merry_christmas", f_code, BLUE); text(x, y, f"({who}):", f_code, WHITE)
x = 150; y += 58
x = text(x, y, "gift = ", f_code, WHITE); text(x, y, '"Merry Christmas!"', f_code, ORANGE)
x = 150; y += 58
text(x, y, "tree = [", f_code, WHITE)

colors = [GREEN, CYAN, YELLOW, PINK, ORANGE, BLUE]
y += 30
star = "★"
sw = d.textlength(star, font=f_star)
d.text(((W - sw) / 2, y), star, font=f_star, fill=(255, 210, 80))
y += 62
for row in rows:
    s = f'"{row}",'
    tw = d.textlength(s, font=f_tree)
    bx = (W - tw) / 2
    d.rounded_rectangle([bx - 14, y - 4, bx + tw + 14, y + 40], radius=8, fill=(14, 58, 40))
    cx = bx
    for ch in s:
        c = random.choice(colors) if ch in "*+@•" else (150, 240, 175)
        if ch == '"':
            c = (120, 160, 140)
        d.text((cx, y), ch, font=f_tree, fill=c)
        cx += d.textlength(ch, font=f_tree)
    y += 50
trunk = '"|||||"'
tw = d.textlength(trunk, font=f_tree)
d.rounded_rectangle([(W - tw) / 2 - 14, y - 4, (W + tw) / 2 + 14, y + 40], radius=8, fill=(70, 42, 24))
d.text(((W - tw) / 2, y), trunk, font=f_tree, fill=(230, 170, 110))
y += 70
text(150, y, "]", f_code, WHITE); y += 58
x = 150
x = text(x, y, "for ", f_code, PURPLE); x = text(x, y, "row ", f_code, WHITE); x = text(x, y, "in ", f_code, PURPLE); text(x, y, "tree:", f_code, WHITE)
y += 58; x = 210
x = text(x, y, "print", f_code, BLUE); x = text(x, y, "(f", f_code, WHITE); text(x, y, '"{row:^56}"', f_code, ORANGE); text(x + d.textlength('"{row:^56}"', font=f_code), y, ")", f_code, WHITE)
y += 58; x = 150
x = text(x, y, "print", f_code, BLUE); x = text(x, y, "(f", f_code, WHITE); text(x, y, '"{gift:^56}"', f_code, ORANGE); text(x + d.textlength('"{gift:^56}"', font=f_code), y, ")", f_code, WHITE)
y += 80; x = 90
x = text(x, y, "merry_christmas", f_code, BLUE); text(x, y, f"({who})", f_code, WHITE)

img.save("/home/hatch/workspace/your_files/merry-christmas-team.png")
print("saved")
