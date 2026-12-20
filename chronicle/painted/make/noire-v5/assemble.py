# Alaron Noire v5: picture (12 Omni clips upscaled to 1080p30 + black + end cards), sound (voice, Lyria score ducked, clip ambience),
# subtitles (.srt from the forced alignment). Mixed in numpy, ffmpeg only decodes/encodes.
import json, subprocess, sys, os, numpy as np
V = sys.argv[1]; OUT = V + '/out'; os.makedirs(OUT, exist_ok=True); os.makedirs(V + '/tmp', exist_ok=True)
TL = json.load(open(V + '/timeline.json')); AL = json.load(open(V + '/align.json')); LINES = json.load(open(V + '/lines.json'))
SR, FPS = 48000, 30; SHOTS_END = TL[-1]['t0'] + TL[-1]['dur']; BLACK = 1.5; CARDS = 14.6; END = SHOTS_END + BLACK + CARDS; N = int(round(END * SR))
run = lambda *a: subprocess.run(a, check=True)
# ---- picture
parts = []
for s in TL:
  i = f"s{s['n']:02d}"; src = f'{V}/clips/{i}.mp4'; dst = f'{V}/tmp/{i}.mp4'; vf = f"scale=1920:1080:flags=lanczos,unsharp=5:5:0.6,fps={FPS},trim=duration={s['dur']},setpts=PTS-STARTPTS"
  if s['n'] == 1: vf += ',fade=in:st=0:d=1.2'
  if s['n'] == TL[-1]['n']: vf += f",fade=out:st={s['dur'] - 1.8}:d=1.8"
  # a clip a frame or two short is held on its last frame
  run('ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', f"tpad=stop_mode=clone:stop_duration=1,{vf}", '-an', '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', '-pix_fmt', 'yuv420p', dst)
  parts.append(dst)
run('ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=black:s=1920x1080:r={FPS}:d={BLACK}', '-c:v', 'libx264', '-crf', '15', '-pix_fmt', 'yuv420p', V + '/tmp/black.mp4')
parts += [V + '/tmp/black.mp4', V + '/cards/cards.mp4']
open(V + '/tmp/list.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', V + '/tmp/list.txt', '-c', 'copy', V + '/tmp/picture.mp4')
# ---- sound
def load(p, ss=0, d=None):
  a = ['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', p] + (['-t', str(d)] if d else []) + ['-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
  return np.frombuffer(subprocess.run(a, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
rms = lambda a: float(np.sqrt(np.mean(a.astype(np.float64) ** 2)) + 1e-9)
db = lambda x: 10 ** (x / 20)
def place(bus, a, t):
  s = int(round(t * SR)); e = min(N, s + len(a))
  if e > s: bus[s:e] += a[:e - s]
def fade(a, fi, fo):
  n = len(a); i, o = min(n, int(fi * SR)), min(n, int(fo * SR))
  if i: a[:i] *= np.linspace(0, 1, i, dtype=np.float32)[:, None]
  if o: a[n - o:] *= np.linspace(1, 0, o, dtype=np.float32)[:, None] ** 2
  return a
VO = db(-20)  # voice RMS target
voice = np.zeros((N, 2), np.float32); active = np.zeros(N, np.float32)
for s in TL:
  n = f"{s['n']:02d}"; a = load(AL[n]['file']); a *= VO / rms(a[np.abs(a).max(1) > 0.01]); place(voice, a, s['vo'])
  st = int(s['vo'] * SR); active[st:st + len(a)] = 1
# ducking envelope: 1 where the voice speaks (with 0.4 s attack/0.9 s release), smoothed
k = int(0.6 * SR); env = np.convolve(active, np.ones(k, np.float32) / k, mode='same'); env = np.clip(env * 1.6, 0, 1)
mus = load(V + '/music/score_a.mp3'); m = np.zeros((N, 2), np.float32); m[:min(N, len(mus))] = mus[:N]
mbase = db(-26) / rms(mus[:int(118 * SR)])  # music bed level under the shots
g = mbase * (1 - 0.55 * env)  # about -7 dB under her voice
cs = int((SHOTS_END + 0.5) * SR); g[cs:] = np.linspace(g[cs], mbase * db(5), int(1.0 * SR)).tolist() + [mbase * db(5)] * (N - cs - int(1.0 * SR))  # cards: let it swell
music = m * g[:, None].astype(np.float32)
amb = np.zeros((N, 2), np.float32)
MUTE = {2: None, 5: None, 11: None, 4: 8.0}  # None = whole section, a number = mute up to that second
def soft(a, thr):  # tame bangs: smooth limiter above thr
  x = np.abs(a); over = x > thr; a = a.copy(); a[over] = np.sign(a[over]) * (thr + (x[over] - thr) * 0.15); return a
for s in TL:
  i = f"s{s['n']:02d}"
  try: a = load(f'{V}/clips/{i}.mp4', 0, s['dur'])
  except Exception: continue
  if len(a) < SR or (s['n'] in MUTE and MUTE[s['n']] is None): continue  # sections whose generated sound has stray voices
  if s['n'] in MUTE: a[:int(MUTE[s['n']] * SR)] = 0
  a *= db(-33) / rms(a); a = soft(a, db(-27)); place(amb, fade(a, 0.15, 0.25), s['t0'])
# rain under the black and the cards: the last clip's ambience looped, fading out with the title
last = load(f"{V}/clips/s{TL[-1]['n']:02d}.mp4"); last *= db(-35) / rms(last)
tail = np.concatenate([last] * 6)[:int((END - SHOTS_END + 1) * SR)]; place(amb, fade(tail, 1.0, 4.0), SHOTS_END - 1)
mix = voice + music + amb
pk = np.abs(mix).max(); mix *= min(1.0, db(-1.5) / pk); print('peak before limit', round(20 * np.log10(pk), 1), 'dBFS')
fade(mix[int((END - 0.3) * SR):], 0, 0.3)
def wav(a, p): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s16le', p], input=a.astype(np.float32).tobytes(), check=True)
wav(mix, V + '/tmp/mix_raw.wav')
run('ffmpeg', '-v', 'error', '-y', '-i', V + '/tmp/mix_raw.wav', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', str(SR), '-c:a', 'pcm_s16le', V + '/tmp/mix.wav')
# ---- subtitles: one cue per phrase group (<= 48 chars), timed from the alignment
def ts(t): h, r = divmod(t, 3600); m_, s_ = divmod(r, 60); return f'{int(h):02d}:{int(m_):02d}:{int(s_):02d},{int(round((s_ % 1) * 1000)) % 1000:03d}'
cues = []
for s in TL:
  n = f"{s['n']:02d}"; ph = AL[n]['phrases']; grp = []
  for p in ph:
    if grp and len(' '.join(x['text'] for x in grp) + ' ' + p['text']) > 48: cues.append(grp); grp = []
    grp.append(dict(p, t=s['vo']))
  if grp: cues.append(grp)
srt = []
for i, g_ in enumerate(cues):
  a = g_[0]['t'] + g_[0]['start']; b = g_[-1]['t'] + g_[-1]['end'] + 0.35
  if i + 1 < len(cues): b = min(b, cues[i + 1][0]['t'] + cues[i + 1][0]['start'] - 0.05)
  srt.append(f"{i + 1}\n{ts(a)} --> {ts(b)}\n{' '.join(x['text'] for x in g_)}\n")
open(OUT + '/AlaronNoire_intro_v5.srt', 'w').write('\n'.join(srt))
# ---- mux: clean + subtitled
run('ffmpeg', '-v', 'error', '-y', '-i', V + '/tmp/picture.mp4', '-i', V + '/tmp/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', OUT + '/AlaronNoire_intro_v5_clean.mp4')
sty = "FontName=DejaVu Serif,FontSize=13,PrimaryColour=&H00C0DCE8,OutlineColour=&H90000000,BorderStyle=1,Outline=1.2,Shadow=0,MarginV=34"
run('ffmpeg', '-v', 'error', '-y', '-i', OUT + '/AlaronNoire_intro_v5_clean.mp4', '-vf', f"subtitles={OUT}/AlaronNoire_intro_v5.srt:force_style='{sty}'", '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', OUT + '/AlaronNoire_intro_v5.mp4')
print('end', END, 's')
