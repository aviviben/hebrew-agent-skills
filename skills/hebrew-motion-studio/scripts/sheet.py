#!/usr/bin/env python3
"""hebrew-motion-studio: contact sheet for checking frames before a full render.

  python sheet.py anim.html 0.5 1.5 2.5 3.5      ->  sheet.png (6 frames per row, time written on each)

Look at every frame: no cut or mirrored Hebrew, text inside the safe area, nothing overlapping, enough contrast.
"""
import io, os, sys
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw


def main():
    if len(sys.argv) < 3:
        sys.exit('usage: python sheet.py anim.html t1 t2 ...')
    html, ts = sys.argv[1], [float(x) for x in sys.argv[2:]]
    shots = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file:///' + os.path.abspath(html).replace(os.sep, '/'))
        info = pg.evaluate('setup()') or {}
        w, h = int(info.get('W', 1080)), int(info.get('H', 1920))
        pg.set_viewport_size({'width': w, 'height': h})
        for t in ts:
            pg.evaluate(f'render({t})')
            im = Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
            shots.append((t, im.resize((360, int(360 * h / w)))))
        b.close()
    tw, th = shots[0][1].size
    cols = min(6, len(shots))
    sheet = Image.new('RGB', (tw * cols, th * ((len(shots) + cols - 1) // cols)), 'white')
    d = ImageDraw.Draw(sheet)
    for i, (t, im) in enumerate(shots):
        x, y = (i % cols) * tw, (i // cols) * th
        sheet.paste(im, (x, y))
        d.rectangle([x, y, x + 70, y + 26], fill='black')
        d.text((x + 6, y + 6), f'{t:.2f}s', fill='white')
    out = os.path.join(os.path.dirname(os.path.abspath(html)), 'sheet.png')
    sheet.save(out)
    print('saved', out, '| page errors:', errs[:3] if errs else 'none')


if __name__ == '__main__':
    main()
