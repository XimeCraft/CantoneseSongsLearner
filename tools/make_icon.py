"""Make the app icon from a square picture.

    uv run --with pillow --with numpy python tools/make_icon.py assets/icon.png assets

Writes into the folder given last:
  windowIcon.icns / .ico / .jpg   macOS window and app icon (rounded, with shadow)
and docs/icon.png, the one on top of the README.

Needs the iconutil command of macOS.
"""
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

S = 2048                      # working size, downscaled 2x for clean edges
BODY = int(S * 824 / 1024)    # macOS icon grid: 824px body on a 1024 canvas
OFF = (S - BODY) // 2
RADIUS = int(BODY * 0.225)
ROOM = 0.92                   # size of the picture in the body, so the round corners cut nothing off


def artwork(path, size):
    """The picture a little smaller on a size x size square, its background carried on to the edges."""
    inner = int(size * ROOM)
    pad = (size - inner) // 2
    picture = Image.open(path).convert('RGB').resize((inner, inner), Image.LANCZOS)
    sides = ((pad, size - inner - pad), (pad, size - inner - pad))
    pixels = np.asarray(picture)
    edge = np.pad(pixels, (*sides, (0, 0)), mode='edge')
    # the background from the picture's border alone: what is drawn on it must not smear into it
    border = np.concatenate([pixels[0], pixels[-1], pixels[:, 0], pixels[:, -1]])
    around = edge.copy()
    around[pad:pad + inner, pad:pad + inner] = np.median(border, axis=0)
    body = Image.fromarray(around).filter(ImageFilter.GaussianBlur(size // 40))
    # fade the picture in over its outermost pixels, so there is no line where it begins
    fade = Image.new('L', (size, size), 0)
    soft = size // 160
    ImageDraw.Draw(fade).rectangle([pad + soft, pad + soft, pad + inner - soft, pad + inner - soft], fill=255)
    body.paste(Image.fromarray(edge), (0, 0), fade.filter(ImageFilter.GaussianBlur(soft / 2)))
    return body.convert('RGBA')


def mac_icon(path):
    """Rounded body with a soft shadow on a transparent canvas, like system icons."""
    canvas = Image.new('RGBA', (S, S), (0, 0, 0, 0))

    shadow = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle([OFF, OFF + 24, OFF + BODY, OFF + BODY + 24], RADIUS, fill=(0, 0, 0, 90))
    canvas.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(36)))

    mask = Image.new('L', (BODY, BODY), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, BODY - 1, BODY - 1], RADIUS, fill=255)
    canvas.paste(artwork(path, BODY), (OFF, OFF), mask)
    return canvas.resize((1024, 1024), Image.LANCZOS)


def write_icns(icon, path):
    with tempfile.TemporaryDirectory() as tmp:
        iconset = os.path.join(tmp, 'icon.iconset')
        os.mkdir(iconset)
        for s in (16, 32, 128, 256, 512):
            icon.resize((s, s), Image.LANCZOS).save(f'{iconset}/icon_{s}x{s}.png')
            icon.resize((s * 2, s * 2), Image.LANCZOS).save(f'{iconset}/icon_{s}x{s}@2x.png')
        subprocess.run(['iconutil', '-c', 'icns', iconset, '-o', path], check=True)


def main(path, out):
    os.makedirs(out, exist_ok=True)

    icon = mac_icon(path)
    write_icns(icon, f'{out}/windowIcon.icns')
    icon.save(f'{out}/windowIcon.ico', sizes=[(256, 256), (128, 128), (64, 64), (32, 32), (16, 16)])
    flat = Image.new('RGB', icon.size, (255, 255, 255))
    flat.paste(icon, mask=icon.split()[3])
    flat.resize((400, 400), Image.LANCZOS).save(f'{out}/windowIcon.jpg', quality=92)

    icon.resize((256, 256), Image.LANCZOS).save(os.path.join(PROJECT, 'docs', 'icon.png'))
    print('written to', out, 'and docs/icon.png')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
