"""Storyboard + level module for Level 15, No Chains (session 10/12/2026). Pattern: make/14.py. Run from chronicle/: python painted/make/15.py
Story (session 15 events): in the wurm's cavern under the last moonwell, a dark-cloaked priestess bursts out of the wurm with two
half-moon blades, stabs Oathbreaker Valerys for his blood; Lucien roars GET UP; Arthas's hand and light, Valerys rises for his sons
and his oath passes to them; Arthas kills her (High Priestess Errit, a traitor). A horde and the mind flayer, sulphur, Severin in
Lucien's head: the price is blood, it has to be Nerrissa; he stabs her with the ritual dagger. Severin forces Baphomet into Dolkan,
Lucien drives the dagger in, the dark rushes into the blade and offers him the throne; he refuses the chain and banishes Baphomet;
the cave falls apart and they run. Lyrics: Rasmus's Suno text. Line times: painted/no-chains/line_times.json (Gemini alignment
averaged with a transcription, snapped to beats; the shout before the last choruses found by ear-check at 4:04.4)."""
import json
LT = json.load(open('painted/no-chains/line_times.json')); LY = json.load(open('painted/no-chains/lyrics.json'))
BEATS = json.load(open('painted/no-chains/beats.json'))
near = lambda l, t: min(l, key=lambda x: abs(x - t))
def snap(t, k):
    if k not in ('cut', 'flash') or t == 0: return t
    h, r, e = near(BEATS['hits'], t), near(BEATS['bars'], t), near(BEATS['beats'], t)
    return h if abs(h - t) <= 0.25 else r if abs(r - t) <= 0.2 else e
L = lambda i, dt=0: round(LT[i] + dt, 2)
LU, A, C, V, DR, W, BA, DO, SV, PR = 'lucien', 'arthas', 'cedric', 'valerys', 'drow', 'wittan', 'baphomet', 'dolkan', 'severin', 'priestess'
B14 = json.load(open('painted/14-hunt-valerys.json'))['cast']; T = json.load(open('painted/14-tyrs-price.json'))['cast']; B11 = json.load(open('painted/11-hunger-grows.json'))['cast']
CAST = {k: B14[k] for k in (LU, A, C, V, DR, W, BA)}
CAST[DO] = T[DO]; CAST[SV] = B11[SV]
CAST[PR] = ("a servant of Baphomet: a tall gaunt woman in a black hooded robe stitched with dark red goat-horn sigils, a pale cold sharp face, "
            "cruel calm eyes, a small horned iron pendant at her throat, wielding two curved half-moon blades that glow a sickly pale white")
LUC = "Lucien Vale (long blond hair, pointed ears, burgundy coat) "
NE = "Nerrissa (the drow woman: dark purple-grey skin, long white hair) "
ONLY = ", exactly these people and no one else"
NP = ", no people"
MEM = "painted like a faded warm memory, soft golden haze, muted colours, "
DEEP = "deep underground in the Down Deep, a lightless world of caverns, rock ceilings, no sky, painted as a real place at full scale, "
GREAT = DEEP + "in the wurm's massive cavern beneath the last moonwell, its floor torn and cracked, rubble everywhere, a high rock ceiling lost in darkness, a glimmer of the moonwell's pale light far above, "
VEIL = "A vision beyond a torn veil of dark light: a bottomless underground abyss, "
SUL = GREAT + "a thick yellow sulphur cloud rolling over the floor, "
S_ = [  # (t, in, who, fx, scene, extra)
 # intro: Lucien tells the end
 (0, 'black', [LU], ['embers'], "night on a rocky hillside above the island of Alaron, a small campfire, " + LUC + "sitting alone by it, seen from far", {'grade': 'cold'}),
 (L(0), 'fade', [LU], ['embers'], "close-up of " + LUC + "by a small campfire at night, weary, firelight on his face, about to tell a story", {}),
 (L(1), 'cut', [], ['embers'], "close-up of a dark ritual dagger lying across an open palm by firelight, faint chains reflected in its blade" + NP, {}),
 (L(2), 'cut', [V], ['dust'], GREAT + "Oathbreaker Valerys fallen to his knees in the dust, gripping his chest" + ONLY, {'grade': 'cold'}),
 (L(2, 3.2), 'cut', [DR], ['embers'], MEM + DEEP + NE + "smiling softly in warm ember light, close-up", {}),
 (L(3), 'cut', [], ['dust'], DEEP + "a broken chain of tarnished gold lying on dark cave stone, one link snapped open, dust settling" + NP, {}),
 (28.9, 'fade', [], ['dust'], GREAT + "the colossal pale serpent-wurm writhing in agony in the middle of the cavern, rocks falling" + NP, {'shake': 0.3}),
 (33.5, 'flash', [PR], ['sparks'], GREAT + "HERO: two curved glowing half-moon blades bursting out through the wurm's hide from inside, the black-hooded priestess stepping out of the dying beast" + ONLY, {'shake': 0.4}),
 (37.8, 'cut', [PR, LU], ['dust'], GREAT + "the hooded priestess hurling a stone with impossible force, " + LUC + "knocked flying off his feet" + ONLY, {}),
 (41.6, 'cut', [PR, V], ['dust'], GREAT + "the hooded priestess driving one half-moon blade toward kneeling Valerys' chest, he gasps (no gore)" + ONLY, {'grade': 'red'}),
 # verse 1: the oath
 (L(4), 'cut', [V], ['dust'], GREAT + "Valerys kneeling in the dust, a faint chain of pale golden light wrapped tight around his chest" + ONLY, {}),
 (L(5), 'cut', [V], ['dust'], GREAT + "close-up of Valerys' blackened gold sun emblem cracking, dark corruption creeping across his chest under the chain of light" + ONLY, {}),
 (L(6), 'cut', [C, A, V], ['dust'], GREAT + "Cedric dragging his father backwards away from the fight, Arthas kneeling at his side pleading" + ONLY, {}),
 (L(7), 'cut', [V], ['dust'], GREAT + "Valerys bowing his head on his knees, refusing, the dark creeping up his neck" + ONLY, {'grade': 'cold'}),
 # verse 2: the shout
 (L(8), 'cut', [LU], ['dust'], GREAT + LUC + "pushing himself up from the rubble, bleeding, alone, looking at Valerys" + ONLY, {}),
 (L(9), 'cut', [DR], ['sparks'], DEEP + NE + "fighting gracefully with two blades, white hair flying, a flash of memory" + ONLY, {}),
 (L(10), 'cut', [LU, V], ['dust'], GREAT + LUC + "roaring into the face of kneeling Valerys, fists clenched" + ONLY, {'shake': 0.2}),
 (L(11), 'cut', [A, C], ['sparks'], GREAT + "Arthas down on one knee bleeding, Cedric standing over him fighting the hooded priestess's blades off" + ONLY, {}),
 (L(12), 'flash', [LU], ['sparks'], GREAT + "HERO: close-up of " + LUC + "screaming with everything he has, veins on his neck, the cavern shaking" + ONLY, {'shake': 0.5}),
 (84.0, 'cut', [PR, LU], ['sparks'], GREAT + "the hooded priestess sweeping her two glowing half-moon blades in an arc, " + LUC + "cut down and falling" + ONLY, {'shake': 0.3}),
 (89.5, 'cut', [LU], ['dust'], GREAT + LUC + "lying in the rubble, then dragging himself back up on one arm" + ONLY, {}),
 (94.5, 'cut', [C, PR], ['sparks'], GREAT + "Cedric the bald monk throwing fast blows at the hooded priestess, her blades flashing" + ONLY, {}),
 # verse 3: the father rises
 (L(13), 'flash', [A, V], ['sparks'], GREAT + "HERO: Arthas kneeling with his hand on his father's chest, a radiant golden light breaking through the black corruption" + ONLY, {}),
 (L(14), 'cut', [V], ['sparks'], GREAT + "Valerys slowly rising to his feet, the darkness falling away from him like ash" + ONLY, {}),
 (L(15), 'cut', [V, A, C], ['sparks'], GREAT + "Valerys holding both his sons, Arthas and Cedric, in his arms, for the first time a father" + ONLY, {}),
 (L(16), 'cut', [V, A, C], ['sparks'], GREAT + "the golden light of the old oath flowing out of Valerys into Arthas and Cedric, a sun of Tyr glowing above them" + ONLY, {}),
 # chorus 1
 (L(17), 'flash', [A, PR], ['sparks'], GREAT + "HERO: Arthas striking the hooded priestess down with a sword of radiant steel, a burst of holy light" + ONLY, {'shake': 0.3}),
 (L(18), 'cut', [LU], ['embers'], GREAT + LUC + "with fire burning in both fists, tearing apart a chain of dark iron" + ONLY, {}),
 (L(19), 'cut', [], ['embers'], "dark iron chain links bursting apart into glowing sparks against black" + NP, {}),
 (L(20), 'cut', [LU, A, C, V], ['sparks'], GREAT + "Lucien, Arthas, Cedric and their father Valerys standing together in the dust, battered, alive" + ONLY, {}),
 (130.5, 'cut', [PR], ['dust'], GREAT + "the black-hooded priestess fallen on the cave floor, her two half-moon blades dark, her hood fallen back" + ONLY, {'grade': 'cold'}),
 # verse 4: the price
 (L(21), 'flash', [], ['ash'], SUL + "the ground splitting open, a horde of monsters pouring up out of the dark crack" + NP, {'shake': 0.5}),
 (L(22), 'cut', [], ['ash'], SUL + "behind the horde, the tall silhouette of a mind flayer, tentacled face in shadow, only its outline" + NP, {}),
 (L(23), 'cut', [SV], ['ash'], "Severin's face forming in a swirling yellow sulphur cloud, long silver-white hair, mint-green eyes, whispering" + ONLY, {}),
 (L(24), 'cut', [LU, DR], ['ash'], SUL + LUC + "turning to look at " + NE + ", horror in his eyes" + ONLY, {}),
 # verse 5: Nerrissa
 (L(25), 'cut', [DR], ['ash'], SUL + "close-up of " + NE + "looking at Lucien, understanding and forgiving, a single tear running slowly down her cheek" + ONLY, {}),
 (L(26), 'cut', [LU, DR], ['ash'], SUL + "HERO: dramatic and heartbreaking: " + LUC + "and " + NE + "pressed close, foreheads almost touching, his ritual dagger glowing dark between them, her hand closing over his on the hilt as if she lets him, a single tear running down Lucien's cheek, her eyes closing (no blood, no wound shown)" + ONLY, {'grade': 'cold'}),
 (L(27), 'cut', [DR], ['fireflies'], SUL + NE + "lying still, a soft warm light rising out of her like a last ember and drifting away into the dark" + ONLY, {}),
 (L(28), 'cut', [LU, DR], ['ash'], SUL + "HERO: " + LUC + "on his knees holding " + NE + "limp in his arms, his face twisted with grief, a tear falling from his cheek onto hers" + ONLY, {}),
 (L(29), 'cut', [LU], ['ash'], SUL + "extreme close-up of " + LUC + "'s face, one tear running down his cheek, eyes red, jaw set against the grief" + ONLY, {}),
 (L(30), 'fade', [DR], ['fireflies'], "close-up of " + NE + "'s still face, peaceful, white hair spread on dark stone, a faint warm glow" + ONLY, {}),
 # instrumental: Baphomet into Dolkan
 (181.5, 'fade', [SV], ['ash'], SUL + "HERO: Severin standing in the sulphur, palms thrust out, green magic exploding from her hands" + ONLY, {}),
 (187.5, 'cut', [DO, BA], ['ash'], SUL + "the ancient duergar Dolkan seized, eyes burning yellow, the huge horned shadow of Baphomet forced down into him" + ONLY, {'shake': 0.3}),
 (193.5, 'cut', [LU, DO], ['ash'], SUL + LUC + "lunging at possessed Dolkan, the ritual dagger raised" + ONLY, {}),
 (199.0, 'flash', [LU, DO], ['ash'], SUL + "the ritual dagger driven into possessed Dolkan's shoulder (no gore), the air itself rushing into the blade" + ONLY, {'shake': 0.4}),
 (205.0, 'cut', [SV], ['ash'], SUL + "Severin screaming NO, arms out, her hair whipping in the rushing wind" + ONLY, {}),
 # verse 6: the offer
 (L(31), 'cut', [LU], ['ash'], SUL + "a torrent of darkness rushing into the glowing dagger in " + LUC + "'s hand, his arm shaking" + ONLY, {'shake': 0.2}),
 (L(32), 'cut', [LU, BA], ['embers'], VEIL + "HERO: " + LUC + "seated on a throne of black horn and bone above a sea of kneeling beasts, the burning eyes of Baphomet behind the throne" + ONLY, {}),
 (L(33), 'cut', [LU], ['embers'], VEIL + "a crown of black horns floating before " + LUC + ", offered" + ONLY, {}),
 (L(34), 'cut', [], ['embers'], "close-up of a single chain of gold closing around a wrist, glowing, the price" + NP, {}),
 # bridge: memories
 (L(35), 'fade', [LU], ['ash'], MEM + "years ago: a young " + LUC + "chained to a stone altar in a dark ritual circle, candles, a dagger above him", {}),
 (L(36), 'cut', [SV], ['fireflies'], MEM + "years ago: Severin holding the ritual dagger over the circle, a soft green light, unreadable face" + ONLY, {}),
 (L(37), 'cut', [LU], ['embers'], MEM + LUC + "drinking and playing his flute in a crowded smoky tavern, laughing, running from it all" + ONLY, {}),
 (L(38), 'cut', [LU, BA], ['embers'], VEIL + LUC + "standing, turning his back on the throne of horn, the burning eyes behind it" + ONLY, {}),
 # the shout + choruses
 (L(39), 'flash', [LU], ['sparks'], VEIL + "HERO: " + LUC + "shouting, the golden chain on his wrist snapping apart in a burst of light" + ONLY, {'shake': 0.5}),
 (L(40), 'cut', [BA], ['embers'], VEIL + "Baphomet in his chains dragged down and away into the bottomless abyss, falling" + ONLY, {'shake': 0.3}),
 (L(41), 'cut', [], ['embers'], VEIL + "the throne of black horn and bone crumbling into ash" + NP, {}),
 (L(42), 'cut', [], ['embers'], "a heap of dark iron chains burning away in white-hot fire" + NP, {}),
 (L(43), 'cut', [LU], ['sparks'], SUL + LUC + "standing tall, free, the dagger quiet in his hand, light around him, the sulphur clearing" + ONLY, {}),
 (L(44), 'flash', [], ['dust'], GREAT + "the cavern ceiling breaking apart, huge rocks falling" + NP, {'shake': 0.5}),
 (L(45), 'cut', [A, C, V, W], ['dust'], GREAT + "Arthas, Cedric with their father Valerys and Wittan the deep gnome running through falling rock" + ONLY, {'shake': 0.3}),
 (L(45, 1.8), 'cut', [DR], ['dust'], GREAT + NE + "lying still and peaceful on the cave floor, left behind, white hair spread out, rocks and dust falling all around her" + ONLY, {'shake': 0.2}),
 (L(46), 'cut', None, None, None, {'img': L(42)}),
 (L(47), 'cut', None, None, None, {'img': L(20)}),
 (277.0, 'cut', [BA], ['embers'], VEIL + "the burning yellow eye of Baphomet far below in the abyss, shrinking into darkness" + ONLY, {}),
 # verse 7: the way out
 (L(48), 'cut', [BA], ['embers'], VEIL + "Baphomet falling away into the deepest dark, a great bell-like ring of metal on metal" + ONLY, {}),
 (L(49), 'cut', [], ['dust'], DEEP + "the abyss closing with a roar, a column of dust and rock" + NP, {'shake': 0.4}),
 (L(50), 'cut', [LU, A, C, V, W], ['dust'], DEEP + "everyone running up a steep tunnel toward a pale grey light, rocks falling behind them" + ONLY, {}),
 (L(51), 'cut', [LU], ['dust'], DEEP + LUC + "at the tunnel's end in grey dawn light, his back to the dark, not looking back" + ONLY, {}),
 (L(52), 'fade', [LU, A, C, V, W], ['fireflies'], "dawn on a rocky hillside of Alaron, Arthas, Cedric, their father Valerys and Wittan exhausted on the grass, raising fists to " + LUC + ONLY, {}),
 (L(52, 3.9), 'cut', [LU], ['fireflies'], "dawn, close-up of " + LUC + "with a small wry smile that does not reach his eyes" + ONLY, {}),
 (L(53), 'cut', [LU], ['fireflies'], "dawn, " + LUC + "alone, holding a single small glowing amber mushroom in his palm, the light from the deep" + ONLY, {}),
 (L(53, 4.8), 'fade', [DR], ['fireflies'], MEM + NE + "smiling in warm ember light, a memory" + ONLY, {}),
 (L(54), 'fade', [BA], ['ash'], VEIL + "total darkness, one burning eye of Baphomet closing for the last time" + ONLY, {'grade': 'cold'}),
 (L(54, 7.0), 'fade', [LU], ['fireflies'], "dawn over Alaron, " + LUC + "seen from behind, walking away alone along an empty hill path into the light, small in a wide empty landscape, no other people anywhere" + ONLY, {}),
 (334.0, 'black', [], [], "dawn sky over the hills of Alaron, empty" + NP, {}),
]
MOVES = [([0, 0, 0.04], [0, 0, 0.2]), ([-0.04, 0, 0.05], [0.04, 0, 0.12]), ([0, 0, 0.22], [0, 0, 0.05]), ([0.05, 0.02, 0.02], [-0.04, 0, 0.12]), ([0, 0.04, 0.02], [0, 0, 0.18]), ([0.03, 0, 0.08], [-0.03, 0, 0.16])]
shots = []
for i, (t, tr, who, fx, scene, ex) in enumerate(S_):
    m = MOVES[i % len(MOVES)]
    if 'img' in ex: m = ([-m[0][0], m[0][1], m[0][2]], [-m[1][0], m[1][1], m[1][2]])
    d = {'id': 's%02d' % (i + 1), 't': round(snap(t, tr), 2), 'in': tr}
    if who is not None: d['who'] = who; d['fx'] = fx
    d.update(ex); d['move'] = {'from': m[0], 'to': m[1]}
    if scene: d['scene'] = scene.replace('HERO: ', '')
    if scene and 'HERO' in scene: d['hero'] = True
    shots.append(d)
for s in shots:
    if 'img' in s:
        o = [x for x in shots if abs(x['t'] - snap(s['img'], 'cut')) < 0.3 and 'img' not in x][0]; s['img'] = o['id']; s['who'] = o['who']; s['fx'] = o['fx']
ts = [s['t'] for s in shots]; assert all(a < b for a, b in zip(ts, ts[1:])), [(a['id'], b['id']) for a, b in zip(shots, shots[1:]) if a['t'] >= b['t']]
board = {'id': 'no-chains', 'live': True, 'cover': 's57', 'style': json.load(open('painted/14-hunt-valerys.json'))['style'], 'cast': CAST, 'shots': shots}
out = json.dumps({k: v for k, v in board.items() if k != 'shots'}, ensure_ascii=False, indent=2)[:-2] + ',\n  "shots": [\n' + ',\n'.join('    ' + json.dumps(s, ensure_ascii=False) for s in shots) + '\n  ]\n}\n'
json.loads(out); open('painted/15-no-chains.json', 'w').write(out)
# the level module
cues, k = [{'id': 'intro0', 't': 0, 'v': 0.6, 'motes': 'dust', 'stamp': '', 'lines': []}], 0
for sec in LY:
    cues.append({'id': sec['section'], 't': LT[k], 'v': 1, 'motes': 'embers', 'stamp': '', 'lines': sec['lines']}); k += len(sec['lines'])
cues.append({'id': 'end', 't': 330.0, 'v': 0.4, 'motes': 'fireflies', 'stamp': '', 'lines': []})
js = f"""/* Level 15: No Chains (10/12/2026). Lucien sings the end of the hunt. Painted only (painted/15-no-chains.json, made by painted/make/15.py).
   Story (session 15 events): the traitor priestess bursts from the wurm and stabs Oathbreaker Valerys; Lucien roars GET UP; Arthas's hand
   and light raise their father, his oath passes to his sons; Arthas kills her. The horde, the mind flayer, Severin's voice: the price is
   Nerrissa's blood, and Lucien pays it with the ritual dagger. Severin drives Baphomet into Dolkan, the dark rushes into the blade and
   offers Lucien the throne; he refuses the chain and banishes Baphomet to the abyss; the cave falls and they run.
   Lyrics: Rasmus's Suno text. Line times: Gemini forced alignment averaged with a Gemini transcription, snapped to beats; the shout before
   the last choruses ear-checked (4:04.4). Beats: scripts/beats.py. Written by painted/make/15.py. */
(function (root) {{
'use strict';
const C = root.__cw;
const ID = 'no-chains';
const DURATION = 347.2;
const CUES = {json.dumps(cues, ensure_ascii=False)};
const LINE_TIMES = {json.dumps(LT)};
const BEATS = {json.dumps(BEATS)};
const TITLES = [];
C.levels[ID] = {{
  session: 'Level 15 \\u00b7 Session recap \\u00b7 10/12/2026',
  blurb: 'Beneath the last moonwell a father kneels, a priestess bleeds him for a demon, and Lucien pays the price no one should pay. Then the dark offers him a crown, and he will not be chained.',
  length: '6 min', audio: 'levels/15-' + ID + '.mp3',
  titles: TITLES,
  cues: CUES, duration: DURATION, silenceT: 345.5, lineTimes: LINE_TIMES, beats: BEATS,
}};
}})(typeof window !== 'undefined' ? window : globalThis);
"""
open('src/levels/L15-no-chains.js', 'w').write(js)
E = 347.2; dd = [(shots[i + 1]['t'] if i + 1 < len(shots) else E) - s['t'] for i, s in enumerate(shots)]
print(len(shots), 'shots,', sum(1 for s in shots if 'img' not in s), 'paintings,', sum(1 for s in shots if s.get('hero')), 'hero; avg', round(sum(dd) / len(dd), 1), 'min', round(min(dd), 1), 'max', round(max(dd), 1))
