# end cards: black, centred Cinzel, #E8DCC0, fade in/out; the title bigger with a slow push-in and a faint warm glow
import numpy as np, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
V = sys.argv[1]; W, H, FPS = 1920, 1080, 30
FONT = V + '/ref/Cinzel.ttf'; COL = (0xE8, 0xDC, 0xC0)
CARDS = [('crz studios', 3.0, 64), ('in collaboration with Thazud Media', 3.0, 52), ('presents', 2.5, 52), ('', 1.1, 52), ('ALARON NOIRE', 5.0, 150)]
def text_img(txt, size, scale=1.0):
  f = ImageFont.truetype(FONT, int(size * scale)); im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
  if txt == 'ALARON NOIRE':  # letter-spaced title
    sp = int(size * scale * 0.12); ws = [d.textlength(c, font=f) for c in txt]; tw = sum(ws) + sp * (len(txt) - 1)
    x = (W - tw) / 2
    for c, w in zip(txt, ws): d.text((x, H / 2), c, font=f, fill=COL, anchor='lm'); x += w + sp
  else: d.text((W / 2, H / 2), txt, font=f, fill=COL, anchor='mm')
  return im
p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
  '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', V + '/cards/cards.mp4'], stdin=subprocess.PIPE)
for txt, dur, size in CARDS:
  n = int(dur * FPS); base = None if txt == 'ALARON NOIRE' else np.asarray(text_img(txt, size), np.float32)
  for i in range(n):
    t = i / FPS
    fi = 0.8 if txt != 'ALARON NOIRE' else 0.2; fo = 0.7 if txt != 'ALARON NOIRE' else 1.6
    a = min(1, t / fi, (dur - t) / fo); a = max(0, a) ** 1.5
    if base is None:
      s = 1.0 + 0.06 * t / dur; im = text_img(txt, size, s)
      glow = np.asarray(im.filter(ImageFilter.GaussianBlur(28)), np.float32) * np.array([1.25, 0.85, 0.45]) * (0.9 + 0.9 * max(0, 1 - t / 0.8))
      fr = np.clip(np.asarray(im, np.float32) + glow, 0, 255)
    else: fr = base
    p.stdin.write((fr * a).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print('cards', sum(c[1] for c in CARDS), 's')
