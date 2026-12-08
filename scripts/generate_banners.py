from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parents[1] / "assets" / "titles"
OUT.mkdir(parents=True, exist_ok=True)

W, H = 1280, 720
BG = (12, 14, 18)
ACCENT = (212, 175, 106)
MUTED = (160, 165, 175)
WHITE = (245, 245, 245)


def font(size: int, bold: bool = False):
    candidates = [
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/calibrib.ttf" if bold else "C:/Windows/Fonts/calibri.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_banner(filename: str, title: str, subtitle: str, accent=ACCENT):
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    for i in range(H):
        t = i / H
        r = int(BG[0] + (28 - BG[0]) * t * 0.35)
        g = int(BG[1] + (24 - BG[1]) * t * 0.35)
        b = int(BG[2] + (36 - BG[2]) * t * 0.45)
        draw.line([(0, i), (W, i)], fill=(r, g, b))

    draw.rectangle([0, 0, W, 8], fill=accent)
    draw.rectangle([0, H - 8, W, H], fill=accent)

    margin = 80
    draw.rounded_rectangle(
        [margin, margin, W - margin, H - margin],
        radius=28,
        outline=accent,
        width=2,
    )

    brand = font(28, bold=True)
    title_f = font(72, bold=True)
    sub_f = font(32)

    brand_text = "SAYMON LYRICS RAW"
    bw = draw.textlength(brand_text, font=brand)
    draw.text(((W - bw) / 2, 170), brand_text, font=brand, fill=MUTED)

    tw = draw.textlength(title, font=title_f)
    draw.text(((W - tw) / 2, 280), title, font=title_f, fill=WHITE)

    line_w = min(280, tw)
    lx = (W - line_w) / 2
    draw.rectangle([lx, 380, lx + line_w, 384], fill=accent)

    sw = draw.textlength(subtitle, font=sub_f)
    draw.text(((W - sw) / 2, 420), subtitle, font=sub_f, fill=MUTED)

    path = OUT / filename
    img.save(path, "PNG", optimize=True)
    print(path)


BANNERS = [
    ("welcome.png", "Главное меню", "Добро пожаловать"),
    ("appeal.png", "Обращение", "Связь с командой"),
    ("track.png", "Заявка на трек", "Отправка материала"),
    ("confirm.png", "Подтверждение", "Проверьте данные"),
    ("sent.png", "Отправлено", "Заявка на рассмотрении"),
    ("accepted.png", "Принято", "Заявка одобрена"),
    ("rejected.png", "Отклонено", "Заявка отклонена"),
    ("admin.png", "Админ-панель", "Новая заявка"),
]

if __name__ == "__main__":
    for name, title, subtitle in BANNERS:
        draw_banner(name, title, subtitle)
