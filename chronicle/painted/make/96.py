"""Storyboard for "Nisse Nilles Fest" (Rasmus 2026-12-07): a family/kids video, MP4 only, NOT for Chronicle (no PR).
Run from chronicle/: python painted/make/96.py  -> painted/96-nisse.json + src/levels/L96-nisse.js (local only, for recording)
Nisse Nille, the big gnome and the toy animals are painted from Rasmus's photos of his table (cast/ref-*.jpg, gitignored);
the children are invented (Rasmus: only invented children). No brands (no Haribo, no Spider-Man): plain candy, no logos.
Times hang off the sung lines (painted/nisse/line_times.json: Gemini alignment averaged with a transcription, snapped to beats)."""
import json
LT = json.load(open('painted/nisse/line_times.json')); LY = json.load(open('painted/nisse/lyrics.json'))
BE = json.load(open('/tmp/claude-0/-home-user-incharacter/4c6fe062-92b2-561a-8920-c5007bb528dc/scratchpad/nisse/beats.json')) if False else None
L = lambda i, dt=0: round(LT[i] + dt, 2)
NI, TO, K1, K2, K3, K4, RE, GI, DR = 'nille', 'tomte', 'ida', 'bo', 'sofie', 'anton', 'reindeer', 'giraffe', 'dragon'
KIDS = [K1, K2, K3, K4]; TOYS = [RE, GI, DR]
STYLE = ("Warm, joyful hand-painted storybook illustration in the look of a 2D animated family Christmas film: soft painterly brush "
         "strokes, rounded friendly shapes, cosy Christmas-night colours with warm candle and fairy-light glow and colourful disco sparkles, "
         "gentle shadows, lively, silly and happy, cinematic widescreen composition, made for small children. The characters are always "
         "the same, exactly as in their reference sheets, and nobody else unless asked. No text, no letters, no logos, no brand names, "
         "no borders, no white frame or paper edge: the painting fills the whole picture edge to edge. Nothing scary, nothing gross beyond a silly cartoon puff of fart cloud.")
CAST = {
 NI: "Nisse Nille, the little party host: a small hand-knitted Christmas nisse doll come alive: a red knitted suit with fluffy white trim, a black knitted belt with a square yellow buckle, a floppy red knitted hat, a round pale cream felt face with two tiny black dot eyes and a short stringy white yarn beard, long thin grey felt arms, big grey-brown felt boots with red-and-grey striped knitted socks; cheeky, proud and very happy",
 TO: "the big gnome: a tall soft Scandinavian Christmas tomte plush come alive, twice as tall as the children: a huge droopy dark-red velvet hat that covers his eyes, a big round pink nose, a long fluffy white beard down to his tummy, a grey wool body, red mittens, long springy coiled legs and huge round red velvet boots; gentle and goofy",
 K1: "Ida, a girl of about six: bright red curly hair, freckles, a gap-toothed grin, a green knitted Christmas sweater with a white snowflake and red pyjama trousers",
 K2: "Bo, a boy of about seven: short black hair, round glasses, a big laugh, blue-and-white striped pyjamas and woolly red socks",
 K3: "Sofie, a girl of about five: long brown braids with yellow ribbons, rosy cheeks, a purple nightgown with little gold stars",
 K4: "Anton, the smallest, a toddler of about two: a blond tuft of hair, chubby cheeks, a yellow footed onesie with bear ears on the hood, always tumbling and giggling",
 RE: "the toy reindeer come alive: a small glossy rust-orange toy reindeer with short stubby antlers, a big round nose and tiny black eyes",
 GI: "the toy giraffe come alive: a small cream-yellow toy giraffe with orange spots, wobbly bendy legs, a short mane and big googly eyes",
 DR: "the baby dragon come alive: a tiny cream-coloured toy baby dragon with little rounded wings, a curled tail and a happy open smile",
}
A = ("inside the cosy wooden attic of an old Danish farmhouse on Christmas night: low sloping wooden beams, a small round window with "
     "falling snow outside, warm candles and fairy lights, a little spinning disco ball throwing colourful sparkles, piles of colourful "
     "sweets and gummy bears and torn plain sweet wrappers everywhere (no logos), a worn old wooden floor, ")
Y = ("the snowy farmyard of an old red Danish farmhouse on Christmas night: a string of glowing round paper lanterns with laughing "
     "painted faces hung across the yard, warm yellow windows, snow, stars, ")
ONLY = ', exactly these characters and no one else'
NP = ', no characters'
PUFF = 'a small silly green cartoon puff of fart cloud'
S_ = [  # (t, in, who, fx, scene, extra)
 # intro (0-10.7): the attic wakes
 (0, 'black', [], ['snow'], Y + "wide, quiet, the farmhouse asleep under the stars, one round attic window glowing" + NP, {}),
 (5.3, 'fade', [NI], ['dust'], A + "close: the little knitted nisse lying limp on a candy box, then one tiny eye blinking open, a twinkle" + ONLY, {}),
 # chorus 0
 (L(0), 'flash', [NI], ['sparks'], A + "HERO: Nisse Nille jumping up on top of a big candy box, arms wide, shouting, the disco ball bursting into colours" + ONLY, {'shake': 0.2}),
 (L(1), 'cut', KIDS, ['snow'], Y + "the four children in pyjamas tiptoeing across the snow toward the glowing attic window, giggling" + ONLY, {}),
 (L(2), 'cut', [NI] + KIDS, ['sparks'], A + "the children tumbling into the attic through a little hatch, Nisse Nille waving them in" + ONLY, {}),
 (L(3), 'cut', [TO], ['sparks'], A + "the big long-legged gnome unfolding from a corner, springy legs bouncing, a big goofy wave" + ONLY, {}),
 (L(4), 'cut', [K2, NI], ['sparks'], A + "Bo laughing so hard his glasses slip, Nisse Nille next to him with " + PUFF + " behind him, both pinching their noses" + ONLY, {}),
 (L(5), 'cut', TOYS, ['sparks'], A + "the toy reindeer, the toy giraffe and the baby dragon waking up and jumping off a shelf into the candy" + ONLY, {}),
 (L(6), 'cut', KIDS + [NI], ['sparks'], A + "everyone laughing in a happy heap of candy, sparkles all around" + ONLY, {}),
 (L(7), 'cut', [K4], ['sparks'], A + "close: little Anton in his bear onesie giggling with gummy bears in both fists" + ONLY, {}),
 (L(7, 3.2), 'fade', [], ['snow'], Y + "the lanterns with laughing faces swinging gently in the snow" + NP, {}),
 # verse 1
 (L(8), 'cut', [NI], ['sparks'], A + "Nisse Nille standing proudly on a stack of sweet boxes, chest out, like a little king of the party" + ONLY, {}),
 (L(9), 'cut', KIDS, ['sparks'], A + "the four children sitting in a row on the old floor in pyjamas, eyes wide, candy in their laps" + ONLY, {}),
 (L(10), 'cut', KIDS + [TO], ['snow'], Y + "the children and the big gnome out in the snowy yard, everyone ready, lanterns glowing above" + ONLY, {}),
 (L(11), 'cut', [K1], ['snow'], Y + "close: Ida reaching up and tapping one of the laughing-face paper lanterns on the string, it swings and grins" + ONLY, {}),
 (L(12), 'flash', [K2, K3, NI], ['sparks'], A + "a silly moment: Sofie and Bo pointing and shrieking with laughter at Nisse Nille who blushes, " + PUFF + " floating up behind him" + ONLY, {'shake': 0.15}),
 (L(13), 'cut', KIDS + TOYS, ['sparks'], A + "a wobbly parade marching across the attic floor: the children, the reindeer, the giraffe and the baby dragon in a line, crooked grins" + ONLY, {}),
 (L(14), 'cut', KIDS + [NI], ['sparks'], A + "everybody cheering with arms up under the disco ball" + ONLY, {}),
 (L(15), 'cut', [K4], ['sparks'], A + "little Anton tumbling head over heels on a soft pile of cushions, giggling" + ONLY, {}),
 # pre-chorus 1
 (L(16), 'cut', [NI, K3], ['sparks'], A + "Nisse Nille holding out a big bag of sweets to Sofie, come here" + ONLY, {}),
 (L(17), 'cut', [K1, K2], ['sparks'], A + "Ida and Bo grabbing one more bag of sweets each, cheeks already full" + ONLY, {}),
 (L(18), 'flash', KIDS + [TO], ['dust'], A + "everybody stamping on the old wooden floorboards, dust jumping up, the big gnome's springy legs bouncing" + ONLY, {'shake': 0.3}),
 (L(19), 'cut', KIDS, ['sparks'], A + "the children wiggling and bouncing, unable to sit still, legs everywhere" + ONLY, {}),
 # chorus 1
 (L(20), 'flash', [NI, TO], ['sparks'], A + "HERO: Nisse Nille riding on the big gnome's head like a captain, both shouting, the disco ball spinning above" + ONLY, {'shake': 0.2}),
 (L(21), 'cut', [NI] + KIDS, ['sparks'], A + "Nisse Nille leading the children in a conga line between the beams" + ONLY, {}),
 (L(22), 'cut', KIDS, ['snow'], "Full-bleed painting edge to edge: outside, the attic window at night glowing with disco colours, little silhouettes of children dancing inside, snow falling" + NP, {}),
 (L(23), 'cut', KIDS + TOYS, ['sparks'], A + "the children and the toy animals spinning in a ring holding hands and paws" + ONLY, {}),
 (L(24), 'cut', [K1, RE], ['sparks'], A + "Ida and the toy reindeer pinching their noses and laughing at " + PUFF + ONLY, {}),
 (L(25), 'cut', [TO, K2], ['sparks'], A + "the big gnome bending down giggling, " + PUFF + " puffing out by his red boots, Bo laughing so hard he falls over" + ONLY, {}),
 (L(26), 'cut', KIDS, ['sparks'], A + "the four children laughing with their heads thrown back" + ONLY, {}),
 (L(27), 'cut', [NI, K4], ['sparks'], A + "Nisse Nille high-fiving little Anton" + ONLY, {}),
 (L(27, 3.4), 'fade', [], ['sparks'], A + "close: the disco ball spinning, colourful sparkles sweeping over the sweets" + NP, {}),
 # verse 2
 (L(28), 'cut', [K3], ['sparks'], A + "close: Sofie with a sweet bulging in her cheek and a red candy tongue, grinning" + ONLY, {}),
 (L(29), 'cut', KIDS + [TO, NI], ['sparks'], A + "everyone singing with mouths wide open, big and small, the big gnome singing along" + ONLY, {}),
 (L(30), 'cut', KIDS, ['sparks'], A + "laughter rolling around the attic: the children rolling on the floor holding their bellies" + ONLY, {}),
 (L(31), 'cut', [K2], ['dust'], A + "a red rubber ball bouncing across the worn old floorboards, Bo diving after it" + ONLY, {}),
 (L(32), 'flash', [NI, K1, K3], ['sparks'], A + "Nisse Nille waving away " + PUFF + " with his hat, Ida and Sofie holding their noses and laughing" + ONLY, {'shake': 0.15}),
 (L(33), 'cut', KIDS + [TO], ['sparks'], A + "everyone giggling, nobody angry, the big gnome patting heads" + ONLY, {}),
 (L(34), 'cut', TOYS, ['sparks'], A + "the toy giraffe doing a silly wobbly dance on its bendy legs while the baby dragon and the reindeer laugh" + ONLY, {}),
 (L(35), 'cut', [NI], ['sparks'], A + "Nisse Nille doing a little bow on top of the candy box, proud host" + ONLY, {}),
 # pre-chorus 2
 (L(36), 'cut', [NI, K4], ['sparks'], A + "Nisse Nille holding a bag of sweets down to little Anton, who reaches up with both hands" + ONLY, {}),
 (L(37), 'cut', [DR, K3], ['sparks'], A + "the baby dragon and Sofie sharing a bag of gummy bears" + ONLY, {}),
 (L(38), 'flash', KIDS + [TO] + TOYS, ['dust'], A + "everybody stamping on the floor together, dust jumping, candy bouncing" + ONLY, {'shake': 0.3}),
 (L(39), 'cut', KIDS, ['sparks'], A + "the children jumping on the spot, nobody can sit still" + ONLY, {}),
 # chorus 2 (some paintings come back, mirrored)
 (L(40), 'flash', [NI] + KIDS + [TO] + TOYS, ['sparks'], A + "HERO: the whole party under the disco ball: Nisse Nille on the big gnome's head, the four children and the three toy animals dancing" + ONLY, {'shake': 0.2}),
 (L(41), 'cut', None, None, None, {'img': L(21)}),
 (L(42), 'cut', None, None, None, {'img': L(22)}),
 (L(43), 'cut', [K1, K2], ['sparks'], A + "Ida and Bo dancing back to back, arms flung up" + ONLY, {}),
 (L(44), 'cut', None, None, None, {'img': L(24)}),
 (L(45), 'cut', None, None, None, {'img': L(25)}),
 (L(46), 'cut', None, None, None, {'img': L(26)}),
 (L(47), 'cut', [K4, TO], ['sparks'], A + "little Anton sitting on the big gnome's huge red boot, riding it as the gnome dances" + ONLY, {}),
 # bridge
 (L(48), 'fade', [NI] + KIDS, ['sparks'], A + "a slower warm moment: everyone in a cosy heap, " + PUFF + " floating by, wild grins" + ONLY, {}),
 (L(49), 'cut', [K4], ['sparks'], A + "close: little Anton with sticky candy on his little chin, beaming" + ONLY, {}),
 (L(50), 'cut', [NI], ['sparks'], A + "HERO: close-up of Nisse Nille nodding proudly, his dot eyes shining, the disco sparkles on his knitted hat" + ONLY, {}),
 (L(51), 'cut', [NI] + KIDS, ['sparks'], A + "Nisse Nille and the children hugging, the best day of the year" + ONLY, {}),
 # final chorus
 (L(52), 'flash', None, None, None, {'img': L(20), 'shake': 0.2}),
 (L(53), 'cut', [NI] + KIDS + TOYS, ['snow'], Y + "everyone dancing out in the snowy yard under the laughing lanterns, snowflakes swirling" + ONLY, {}),
 (L(54), 'cut', None, None, None, {'img': L(43)}),
 (L(55), 'cut', [TO] + KIDS, ['snow'], Y + "the big gnome swinging two children round and round in the snow" + ONLY, {}),
 (L(56), 'cut', None, None, None, {'img': L(32)}),
 (L(57), 'cut', TOYS, ['snow'], Y + "the toy reindeer, the giraffe and the baby dragon sliding on their bellies through the snow" + ONLY, {}),
 (L(58), 'flash', [NI] + KIDS + [TO] + TOYS, ['sparks'], Y + "HERO: a big group jump in the snowy yard: everyone in the air cheering, lanterns laughing" + ONLY, {'shake': 0.2}),
 (L(59), 'cut', None, None, None, {'img': L(14)}),
 (L(59, 4.2), 'fade', [NI] + KIDS, ['snow'], A + "the end: the attic quiet again, Ida, Bo, Sofie and little Anton (exactly as in their sheets) asleep in a pile of cushions in the corner, Nisse Nille sitting back on his candy box, one eye winking" + ', exactly Nisse Nille and these four sleeping children', {}),
]
MOVES = [([0, 0, 0.04], [0, 0, 0.16]), ([-0.04, 0, 0.05], [0.04, 0, 0.1]), ([0, 0, 0.18], [0, 0, 0.05]), ([0.04, 0.02, 0.02], [-0.03, 0, 0.1]), ([0, 0.03, 0.02], [0, 0, 0.14])]
shots = []
for i, (t, tr, who, fx, scene, ex) in enumerate(S_):
    m = MOVES[i % len(MOVES)]
    if 'img' in ex: m = ([-m[0][0], m[0][1], m[0][2]], [-m[1][0], m[1][1], m[1][2]])
    d = {'id': 'n%02d' % (i + 1), 't': round(t, 2), 'in': tr}
    if who is not None: d['who'] = who; d['fx'] = fx
    d.update(ex); d['move'] = {'from': m[0], 'to': m[1]}
    if scene: d['scene'] = scene.replace('HERO: ', '');
    if scene and 'HERO' in scene: d['hero'] = True
    shots.append(d)
for s in shots:  # 'img' given as the line time of the shot to reuse -> that shot's id
    if 'img' in s:
        o = [x for x in shots if abs(x['t'] - s['img']) < 0.01][0]; assert 'img' not in o, s; s['img'] = o['id']; s['who'] = o['who']; s['fx'] = o['fx']
ts = [s['t'] for s in shots]; assert all(a < b for a, b in zip(ts, ts[1:])), [(a['id'], b['id']) for a, b in zip(shots, shots[1:]) if a['t'] >= b['t']]
ADD = " Painted as a living storybook character in the film's painted style (the photo is of a small toy on a table: keep its design, colours and proportions, not the photo look); no logos, no text."
for k in (NI, TO, RE, GI, DR): CAST[k] += ADD
board = {'id': 'nisse', 'live': True, 'secret': True, 'cover': 'n59', 'style': STYLE, 'cast': CAST, 'shots': shots}
out = json.dumps({k: v for k, v in board.items() if k != 'shots'}, ensure_ascii=False, indent=2)[:-2] + ',\n  "shots": [\n' + ',\n'.join('    ' + json.dumps(s, ensure_ascii=False) for s in shots) + '\n  ]\n}\n'
json.loads(out); open('painted/96-nisse.json', 'w').write(out)
# the level module (local, for recording the MP4 with the Chronicle player)
beats = json.load(open('/tmp/claude-0/-home-user-incharacter/4c6fe062-92b2-561a-8920-c5007bb528dc/scratchpad/nisse/beats.json'))
cues, k = [{'id': 'intro0', 't': 0, 'v': 0.6, 'motes': 'snow', 'stamp': '', 'lines': []}], 0
for sec in LY:
    cues.append({'id': sec['section'], 't': LT[k], 'v': 1, 'motes': 'sparks', 'stamp': '', 'lines': sec['lines']}); k += len(sec['lines'])
DUR = 205.0
js = f"""/* Nisse Nilles Fest (07/12/2026): a family/kids song of Rasmus's, MP4 only, not for Chronicle (made on the nisse-nille branch,
   never merged). Hidden + secret. Board painted/96-nisse.json (painted/make/96.py). */
(function (root) {{
'use strict';
const C = root.__cw;
const ID = 'nisse';
const DURATION = {DUR};
const CUES = {json.dumps(cues, ensure_ascii=False)};
const LINE_TIMES = {json.dumps(LT)};
const BEATS = {json.dumps(beats)};
const TITLES = [];
C.levels[ID] = {{
  session: 'Nisse Nilles Fest', blurb: 'Nisse Nille holder fest, og alle børn er med.',
  length: '3 min', audio: 'levels/96-' + ID + '.mp3',
  hidden: true, secret: true, level: 96, title: 'Nisse Nilles Fest', len: '3:25',
  titles: TITLES,
  cues: CUES, duration: DURATION, silenceT: 203.5, lineTimes: LINE_TIMES, beats: BEATS,
}};
}})(typeof window !== 'undefined' ? window : globalThis);
"""
open('src/levels/L96-nisse.js', 'w').write(js)
E = DUR; dd = [(shots[i + 1]['t'] if i + 1 < len(shots) else E) - s['t'] for i, s in enumerate(shots)]
print(len(shots), 'shots,', sum(1 for s in shots if 'img' not in s), 'paintings,', sum(1 for s in shots if s.get('hero')), 'hero; avg', round(sum(dd) / len(dd), 1), 'min', round(min(dd), 1), 'max', round(max(dd), 1))
