"""Generate the Huasheng GitHub hero banners (1280x320 at 2x).

One dark hero per repository per language. A fixed dark banner reads the same in
GitHub's light and dark themes, the way most polished OSS landing READMEs do.

Brand palette sampled from the official 512x512 logo:
  violet #A375FF -> magenta #FC7CFF -> blush #FFE8FF on near-black plum.

Usage: python3 make_banners.py <logo.png> <out-dir> [key ...]
"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

LOGO = Path(sys.argv[1])
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

W, H = 2560, 640
VIOLET, MAGENTA, BLUSH = (163, 117, 255), (252, 124, 255), (255, 232, 255)
PINGFANG = '/System/Library/Fonts/PingFang.ttc'
HIRAGINO = '/System/Library/Fonts/Hiragino Sans GB.ttc'
SFNS = '/System/Library/Fonts/SFNS.ttf'
SFMONO = '/System/Library/Fonts/SFNSMono.ttf'


def cjk(size, bold=True):
    for path, idx in ((PINGFANG, 8 if bold else 2), (HIRAGINO, 1 if bold else 0)):
        try:
            return ImageFont.truetype(path, size, index=idx)
        except OSError:
            pass
    return ImageFont.load_default()


def latin(size, mono=False, weight=None):
    try:
        f = ImageFont.truetype(SFMONO if mono else SFNS, size)
        if weight and not mono:
            f.set_variation_by_axes([100, 28, 400, weight])
        return f
    except OSError:
        return ImageFont.load_default()


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def gradient_text(img, xy, text, fnt, stops):
    x, y = xy
    d = ImageDraw.Draw(img)
    left, top, right, bottom = d.textbbox((x, y), text, font=fnt)
    width = max(right - left, 1)
    mask = Image.new('L', img.size, 0)
    ImageDraw.Draw(mask).text((x, y), text, font=fnt, fill=255)
    grad = Image.new('RGB', img.size)
    gd = ImageDraw.Draw(grad)
    for i in range(width + 1):
        t = i / width
        seg = min(int(t * (len(stops) - 1)), len(stops) - 2)
        gd.line([(left + i, top - 8), (left + i, bottom + 8)],
                fill=lerp(stops[seg], stops[seg + 1], t * (len(stops) - 1) - seg))
    img.paste(grad, (0, 0), mask)
    return top, bottom


def sparkle(draw, x, y, r, fill):
    pts = []
    for i in range(8):
        ang = math.pi / 4 * i - math.pi / 2
        rr = r if i % 2 == 0 else r * 0.3
        pts.append((x + rr * math.cos(ang), y + rr * math.sin(ang)))
    draw.polygon(pts, fill=fill)


def glow_layer(colours):
    layer = Image.new('RGB', (W, H), (0, 0, 0))
    d = ImageDraw.Draw(layer)
    for cx, cy, rad, col, k in colours:
        for i in range(rad, 0, -10):
            a = (1 - i / rad) ** 2 * k
            d.ellipse([cx - i, cy - i, cx + i, cy + i], fill=tuple(int(v * a) for v in col))
    return layer.filter(ImageFilter.GaussianBlur(70))


def background():
    img = ImageChops.add(Image.new('RGB', (W, H), (13, 7, 18)), glow_layer([
        (300, 340, 580, VIOLET, 0.62),
        (2320, 90, 660, MAGENTA, 0.32),
        (1720, 720, 540, (74, 168, 255), 0.13),
    ]))
    d = ImageDraw.Draw(img)
    for x, y, s in ((1210, 84, 6), (1668, 176, 4), (1972, 512, 5), (2396, 428, 4),
                    (884, 556, 4), (2140, 286, 3), (1408, 540, 3), (2470, 150, 2)):
        sparkle(d, x, y, s * 3, (255, 255, 255))
    return img


def place_logo(img, size, xy):
    logo = Image.open(LOGO).convert('RGBA').resize((size, size), Image.Resampling.LANCZOS)
    ring = Image.new('RGBA', (size + 260, size + 260), (0, 0, 0, 0))
    ImageDraw.Draw(ring).rounded_rectangle([130, 146, size + 130, size + 146],
                                           radius=int(size / 4.6), fill=(46, 0, 68, 170))
    img.paste(ring.filter(ImageFilter.GaussianBlur(46)), (xy[0] - 130, xy[1] - 130), ring.filter(ImageFilter.GaussianBlur(46)))
    img.paste(logo, xy, logo)


def render(key, eyebrow, title, tagline, lang):
    img = background()
    d = ImageDraw.Draw(img)
    logo_size = 292
    logo_y = (H - logo_size) // 2
    place_logo(img, logo_size, (150, logo_y))

    x0 = 540
    eyebrow_font = latin(40, mono=True)
    title_font = cjk(120, True) if lang == 'zh' else latin(112, weight=680)
    tag_font = cjk(50, False) if lang == 'zh' else latin(46)

    _, eb_top, _, eb_bot = d.textbbox((x0, 0), eyebrow, font=eyebrow_font)
    eb_h = eb_bot - eb_top
    mask = Image.new('L', (W, 260), 0)
    ImageDraw.Draw(mask).text((x0, 0), title, font=title_font, fill=255)
    ty = mask.getbbox()[3] - mask.getbbox()[1]
    tg_box = d.textbbox((0, 0), tagline, font=tag_font)
    tg_h = tg_box[3] - tg_box[1]

    gap1, gap2 = 18, 28
    total = eb_h + gap1 + ty + gap2 + tg_h
    y = (H - total) // 2

    d.text((x0, y - eb_top), eyebrow, font=eyebrow_font, fill=(206, 165, 255))
    title_y = y + eb_h + gap1
    gradient_text(img, (x0 - 6, title_y - mask.getbbox()[1]), title, title_font,
                  [BLUSH, (255, 176, 255), MAGENTA, VIOLET])
    d.text((x0, title_y + ty + gap2 - tg_box[1]), tagline, font=tag_font, fill=(228, 220, 240))

    path = OUT / f'{key}-{lang}.png'
    img.save(path, optimize=True)
    return path


SPECS = {
    'org': (
        ('Huasheng', '花生', '一句话到成片：AI 视频创作智能体，也是你的视频工作流平台'),
        ('Huasheng', 'Huasheng', 'One sentence to a publishable video — and a platform for the Flows behind it'),
    ),
    'huasheng-cli': (
        ('huasheng-cli', '花生命令行', '在 Codex、Claude Code 或终端里，一句话做出能发布的视频'),
        ('huasheng-cli', 'hs', 'Make a publishable video from one sentence, in Codex, Claude Code or your terminal'),
    ),
    'huasheng-flows': (
        ('huasheng-flows', '花生工作流', '把一类视频的做法写成程序，发布给所有人用'),
        ('huasheng-flows', 'Flows', 'Turn how you make one kind of video into a program anyone can run'),
    ),
    'dsh-huasheng': (
        ('dsh-huasheng', '花生 × DeepSeek Harness', '和 agent 一起定选题、写稿，侧边看规划、报价和成片'),
        ('dsh-huasheng', 'Huasheng for Harness', 'Plan, script and produce videos with an agent, in a side panel'),
    ),
}

if __name__ == '__main__':
    for key in (sys.argv[3:] or list(SPECS)):
        for lang, fields in zip(('zh', 'en'), SPECS[key]):
            print(render(key, *fields, lang=lang))
