#!/usr/bin/env python3
"""hebrew-motion-studio: render an animation page (window.setup / window.render(t) / window.SFX) to MP4.

  python render.py anim.html --dur 11 --out final.mp4 [--music track.mp3] [--fps 30] [--sub 12] [--test]

How it works: a headless Chromium (Playwright) opens the page, calls render(t) for every sub-frame and takes a
screenshot; ffmpeg averages the sub-frames of each frame (motion blur, half-frame shutter) and encodes H.264
(yuv420p, +faststart so it starts playing at once). Sound effects listed in window.SFX are synthesized with numpy,
mixed with the optional music (faded in/out) and normalized to -14 LUFS for social networks.
--test renders at half size, 15 fps, no blur and no sound: fast checks while you iterate.
Needs: pip install playwright numpy ; python -m playwright install chromium ; ffmpeg on PATH.
"""
import argparse, os, subprocess, sys, wave, shutil
import numpy as np
from playwright.sync_api import sync_playwright


def frames(html, out, dur, fps, sub, scale):
    if shutil.which('ffmpeg') is None:
        sys.exit('ffmpeg was not found on PATH')
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file:///' + os.path.abspath(html).replace(os.sep, '/'))
        info = pg.evaluate('setup()') or {}
        w, h = int(info.get('W', 1080)), int(info.get('H', 1920))
        pg.set_viewport_size({'width': w, 'height': h})
        sfx = pg.evaluate('window.SFX || []')
        vf = [f'tmix=frames={sub}', f'select=eq(mod(n\\,{sub})\\,{sub - 1})', f'setpts=N/({fps}*TB)'] if sub > 1 else []
        if scale != 1:
            vf.append(f'scale={int(w * scale) // 2 * 2}:{int(h * scale) // 2 * 2}')
        cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(fps * sub), '-i', '-']
        if vf:
            cmd += ['-vf', ','.join(vf)]
        cmd += ['-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', str(fps), '-movflags', '+faststart', out]
        ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        n = int(round(dur * fps))
        for k in range(n):
            for j in range(sub):
                t = k / fps + (j * (0.5 / fps) / sub if sub > 1 else 0)
                pg.evaluate(f'render({t:.5f})')
                ff.stdin.write(pg.screenshot(type='jpeg', quality=93))
            if k % fps == 0:
                print(f'  frame {k}/{n}', flush=True)
        b.close()
        ff.stdin.close()
        ff.wait()
        if errs:
            print('page errors:', errs[:3])
    return sfx


def synth(sfx, dur, path):
    sr = 44100
    buf = np.zeros(int(sr * (dur + 1)))
    rng = np.random.default_rng(7)

    def add(t0, sig, gain=1.0):
        i = int(max(0, t0) * sr)
        seg = sig[:max(0, len(buf) - i)] * gain
        buf[i:i + len(seg)] += seg

    def thump():
        tt = np.arange(int(0.35 * sr)) / sr
        f = 45 + 50 * np.exp(-tt * 18)
        return 0.9 * np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-tt * 9) + 0.15 * rng.standard_normal(len(tt)) * np.exp(-tt * 40)

    def pop():
        tt = np.arange(int(0.09 * sr)) / sr
        return 0.35 * np.sin(2 * np.pi * (900 + 1400 * tt / 0.09) * tt) * np.exp(-tt * 45)

    def whoosh():
        n = int(0.32 * sr)
        noise = np.convolve(rng.standard_normal(n), np.ones(40) / 40, 'same')
        return 0.75 * noise * np.sin(np.pi * np.arange(n) / n) ** 2

    def tick():
        tt = np.arange(int(0.03 * sr)) / sr
        return 0.3 * np.sin(2 * np.pi * 2200 * tt) * np.exp(-tt * 160)

    kinds = {'thump': thump, 'pop': pop, 'whoosh': whoosh, 'tick': tick}
    for e in sfx:
        fn = kinds.get(str(e.get('type', '')))
        if fn:
            # a whoosh peaks in its middle, so it starts a little before the cut
            add(float(e.get('t', 0)) - (0.12 if e.get('type') == 'whoosh' else 0), fn(), float(e.get('gain', 1)))
    buf = np.clip(buf, -1, 1)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((buf * 32000).astype('<i2').tobytes())


def mix(video, sfx_wav, music, dur, out):
    inputs = ['-i', video, '-i', sfx_wav]
    if music:
        inputs += ['-i', music]
        fc = (f'[2:a]atrim=0:{dur},afade=t=in:d=0.4,afade=t=out:st={max(0, dur - 1.2)}:d=1.2,volume=0.55[m];'
              f'[1:a]volume=0.9[s];[m][s]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5[a]')
    else:
        fc = '[1:a]loudnorm=I=-14:TP=-1.5[a]'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *inputs, '-filter_complex', fc, '-map', '0:v', '-map', '[a]',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('html')
    ap.add_argument('--dur', type=float, required=True)
    ap.add_argument('--out', default='final.mp4')
    ap.add_argument('--music', default='')
    ap.add_argument('--fps', type=int, default=30)
    ap.add_argument('--sub', type=int, default=12, help='sub-frames per frame for motion blur (1 = none)')
    ap.add_argument('--test', action='store_true', help='half size, 15 fps, no blur, no sound')
    a = ap.parse_args()
    if a.test:
        frames(a.html, a.out, a.dur, 15, 1, 0.5)
        print('test render:', a.out)
        return
    silent = a.out + '.silent.mp4'
    sfx = frames(a.html, silent, a.dur, a.fps, a.sub, 1)
    if not sfx and not a.music:
        os.replace(silent, a.out)
    else:
        wav = a.out + '.sfx.wav'
        synth(sfx, a.dur, wav)
        mix(silent, wav, a.music, a.dur, a.out)
        os.remove(silent); os.remove(wav)
    print('done:', a.out)


if __name__ == '__main__':
    main()
