# Alaron Noire intro v5 (2026-12-20): the kit in Drive (intro_kit: INTRO_SCRIPT.md v2, shots_v2.json, 36 Higgs voice takes),
# made in an Unreal Engine 5 game-cinematic look (Rasmus: "Unreal asset lookalike, closer to realism, but game-ish; more
# pictures than less; 1080p mp4 with music"). Not a Chronicle level: board + paint.mjs only, rendered to mp4 in the scratchpad.
# 12 sections (one voice line each) -> 43 stills -> one Omni reference_to_video clip per section with timed cuts.
#   python3 painted/make/96v5.py  ->  painted/96-noire-v5.json
import json

STYLE = ("Unreal Engine 5 cinematic game trailer still, a high-end real-time 3D render with game-asset realism: realistic PBR "
         "materials (wet cobblestone, worn leather, brass, oak, wool, slate), Lumen global illumination, volumetric fog and light "
         "shafts, rain streaks and wet reflections, warm lantern and candle rim light against deep teal shadows, slightly stylized "
         "game-character faces and proportions (a game render, not a photograph), cinematic lens, shallow depth of field, subtle "
         "film grain, a gritty rain-soaked late-medieval harbour city, dark noir mood, adults only. No text, no letters, no "
         "numbers, no logos, no watermark, no border, no letterbox bars, no elf ears.")

CAST = {
  'maren': "Maren Holt, a human woman in her thirties, shoulder-length wavy dark brown hair, sharp tired hazel eyes, strong brows, "
           "a worn brown leather coat with a high collar and teal lining over a dark laced bodice, dark trousers and boots, and a "
           "black leather glove on her LEFT hand only (her RIGHT hand is bare skin, no glove). Rendered as a realistic Unreal Engine 5 3D game character model with real skin, hair and leather detail, not a painting or illustration",
  'aldraik': "Aldraik, a short, very fat human man in his fifties, completely bald, a big waxed grey moustache and short grey beard, "
             "a loud greedy grin, a black and gold brocade coat over a teal waistcoat, a huge grey fur collar, a heavy gold chain "
             "with a green gem, gold rings with green stones on every fat finger",
  'maren_bare': "Maren Holt before the bite: a human woman in her thirties, shoulder-length wavy dark brown hair, sharp tired hazel eyes, "
                "strong brows, a worn brown leather coat with a high collar and teal lining over a dark laced bodice, dark trousers and "
                "boots; NO gloves, both hands bare skin. Rendered as a realistic Unreal Engine 5 3D game character model",
  'pressman': "an old pressman in his sixties, stooped and wiry, white stubble, round spectacles, a leather apron black with ink, "
              "rolled shirt sleeves",
  'enforcer': "a big burly human enforcer in his forties, shaved head, a broken nose, a crimson tabard with a plain gold coin "
              "emblem over chainmail, leather gloves",
}

NOPEOPLE = " No people at all."
INDOOR = (" INDOORS: a dry room with walls and a ceiling, warm interior light; no rain falling inside, no puddles, no cobblestones, "
          "no street; rain is visible only through the window glass, if at all.")
# (section, voice take, section seconds, [(shot id, who, scene)])
SECTIONS = [
 (1, 't1', 11, [
  ('a01', [], "night, a high aerial view of Callidyr, a rain-soaked late-medieval harbour city of slate roofs and crooked timber "
              "houses, ship masts in the fog, lantern light in wet streets, huge crimson banners hanging from the warehouses, a "
              "dark castle with lit windows on a hill above the city" + NOPEOPLE),
  ('a02', [], "night, street level in Callidyr: a steep wet cobbled street, iron lanterns, crimson banners on the warehouse walls, "
              "a black lacquered carriage with gold trim passing, a few hooded adult townsfolk hurrying through the rain"),
  ('a03', [], "close-up: a brass merchant's balance scale on a dark wooden counter, a fat man's hand with gold rings heaped with gold "
              "coins pressing one pan down, candlelight, rain on the window behind; only the hand is visible"),
  ('a04', [], "night, the castle on the hill above Callidyr seen from below, lit windows, crimson banners whipping in the wind, "
              "lightning in the clouds, rain" + NOPEOPLE)]),
 (2, 't1', 11, [
  ('b01', [], "night, the front of a small print shop on a narrow rainy street, warm light in its small-paned windows, a hanging "
              "wooden shop sign with a carved quill emblem (no letters), puddles reflecting the light" + NOPEOPLE),
  ('b02', ['maren_bare', 'pressman'], "inside the cramped print shop at night: a big wooden printing press, sheets of a penny "
              "broadsheet drying on strings overhead, lantern and candle light; Maren, sleeves rolled up, ink on her fingers, laughs "
              "with the old pressman beside the press. Exactly these two people"),
  ('b03', ['maren_bare'], "inside the print shop: close-up: Maren's ink-stained hands peeling a fresh printed sheet off the press bed, the sheet shows only "
              "blurred grey columns (no readable letters), lantern light, ink glistening, her bare ink-stained fingers, no gloves" + INDOOR),
  ('b04', ['maren_bare'], "inside the print shop at night: medium close-up: Maren holds a fresh broadsheet up to the lantern light and grins, proud, ink smudge on her "
              "cheek, blank sheets hanging behind her; no writing anywhere, no letters, no words; her hands are bare, no gloves" + INDOOR)]),
 (3, 't1', 10, [
  ('c01', [], "inside a small rented room at night: night, a small desk covered in stolen leather ledgers and debt notes with red wax seals, a single candle, rain "
              "running down a small window, an inkwell and a pencil" + NOPEOPLE + INDOOR),
  ('c02', ['maren_bare'], "inside her room at night: close-up of Maren bent over the ledgers at the desk, candlelight on her face from below, intense and "
              "focused, a pencil in her right hand, BOTH hands bare skin, no gloves at all (this is before the bite)" + INDOOR),
  ('c03', [], "inside, on a wooden desk: extreme close-up: a pencil circles a scribbled entry in a ledger so hard the paper tears, the handwriting is "
              "illegible scribbles (no readable letters), candlelight, a woman's bare fingers with ink stains, no glove" + INDOOR)]),
 (4, 't1', 12, [
  ('d01', ['aldraik', 'enforcer'], "day, grey light through the print shop windows: Aldraik strides in laughing, arms wide, "
              "with two big enforcers in crimson tabards behind him; the printing press and hanging sheets around them"),
  ('d02', ['enforcer'], "day: two enforcers in crimson tabards carry the heavy wooden printing press out through the shop door "
              "into the rainy street, straining, papers falling"),
  ('d03', ['aldraik'], "inside the print shop: close-up, day: Aldraik's fat ringed hand tosses a small leather coin purse onto the shop counter, a few "
              "coins spill out, his grinning face behind it" + INDOOR),
  ('d04', ['maren_bare'], "day, outside the print shop in light rain: the wooden quill-emblem shop sign crashes onto the cobbles in a "
              "burst of dust and splinters; Maren stands behind it in the doorway, fists clenched, jaw tight, both hands bare")]),
 (5, 't2', 8, [
  ('e01', [], "inside Aldraik's gilded study: close-up: a black iron stove with its door open, a fat hand with gold rings feeding a stack of handwritten pages "
              "and a broadsheet proof into the flames; only the hand is visible" + INDOOR),
  ('e02', [], "macro close-up INSIDE the open door of the black iron stove: loose handwritten paper pages curling and blackening in roaring "
              "flames on the coals, embers rising, handwriting dissolving (illegible), the iron stove door frame filling the edges, a dark gilded room" + NOPEOPLE + INDOOR),
  ('e03', ['aldraik'], "close-up: Aldraik's smug face lit orange from below by the open stove, he watches the pages burn and "
              "smiles, dark gilded room behind")]),
 (6, 't1', 10, [
  ('f01', ['maren_bare'], "night, a narrow rain-soaked alley between tall timber houses, Maren walks alone with a lantern, glancing "
              "back over her shoulder, both hands bare, fog at the far end"),
  ('f02', [], "night, the same narrow alley: a tall dark shape with no visible face lunges out of the shadows, only a ragged "
              "silhouette and a glint of teeth, rain lit by a lantern"),
  ('f03', ['maren_bare'], "night: Maren thrown back against a wet brick wall in the alley, crying out, her left hand raised to fend "
              "off a dark faceless shadow whose teeth are on her hand, her lantern falling"),
  ('f04', [], "night, close to the ground: a dropped lantern lies on its side on wet cobbles, its light spilling across rain "
              "puddles and a few dark drops of blood" + NOPEOPLE)]),
 (7, 't1', 8, [
  ('g01', [], "close-up in a dim attic, candlelight: a woman's bare left hand resting on a rough table, a fresh bite wound on the "
              "back of the hand with dark veins spreading out from it"),
  ('g02', [], "inside the dim attic: close-up: a woman's right hand pulls a black leather glove onto her left hand, hiding the bite and its dark veins, "
              "candlelight, worn leather coat cuff" + INDOOR),
  ('g03', ['maren'], "close-up of Maren in candlelight flexing her black-gloved left hand in front of her face, grim, tired eyes, "
              "attic darkness behind")]),
 (8, 't0', 13, [
  ('h01', [], "night outside the city walls in heavy rain: guards in crimson tabards with torches push ragged, bitten men and "
              "women (adults) out through a heavy wooden gate into the mud, the high stone wall looming"),
  ('h02', [], "night, rain: a gaunt bitten man in rags on his knees in the mud outside the walls, the heavy gate slamming shut "
              "behind him, torchlight through the gap"),
  ('h03', [], "night, rain: seen from just outside the city wall, looking out over empty muddy fields: far off on top of a dark bare hill stands "
              "one hunched pig-faced beast-man, a small still silhouette against the storm clouds, watching; no other people anywhere"),
  ('h04', [], "close-up at night in the rain: a starving, mad beast-man with a pig's snout, small tusks, matted bristles and "
              "human eyes, in torn rags, breathing steam, lit by distant torchlight")]),
 (9, 't1', 8, [
  ('i01', ['aldraik'], "Aldraik's gaudy great hall at night, gold and crimson everywhere, a huge crystal chandelier, Aldraik in "
              "the middle holding something small up to the light, wide shot"),
  ('i02', [], "close-up: a small glass vial of pale glowing liquid held up between fat fingers covered in gold rings with green "
              "stones, the chandelier blurred behind, the liquid glinting"),
  ('i03', ['aldraik'], "inside Aldraik's gaudy great hall, the chandelier behind him: close-up: Aldraik's greedy grin seen through and behind the small glass vial of pale liquid, candlelight "
              "on his bald head and waxed moustache" + INDOOR)]),
 (10, 't0', 10, [
  ('j01', ['maren'], "night, a bare attic room, rain on a small skylight, one candle: Maren sits on the edge of a narrow bed, "
              "hunched, her black-gloved left hand in her lap, wide shot"),
  ('j02', ['maren'], "close-up inside the bare attic: only hands, no face: a woman's bare right hand counts a few copper and silver coins on an "
              "upturned wooden crate, her black-gloved left hand resting beside them, brown leather coat sleeves, one candle; that is all the money there is"),
  ('j03', ['maren'], "inside the bare attic at night: close-up: Maren grips her twitching black-gloved left hand with her bare right hand, sweat on her face, "
              "breathing hard, candlelight guttering" + INDOOR)]),
 (11, 't0', 10, [
  ('k01', [], "night, inside the dark empty attic looking at its CLOSED plain wooden door, warm lantern light in the gap under "
              "the door with two dark shadows of someone's feet standing OUTSIDE it, the door rattling from a heavy knock" + NOPEOPLE),
  ('k02', ['enforcer'], "night, on narrow rainy wooden stairs outside an attic door: a big enforcer in a crimson tabard holds out a "
              "folded letter sealed with red wax (a plain gold coin emblem in the wax, no letters), rain dripping off him"),
  ('k03', ['maren'], "night: Maren in the half-open attic doorway with a lantern in her bare right hand, staring down at a red wax "
              "seal on a letter held out to her, wary, her face half in shadow"),
  ('k04', ['enforcer'], "close-up at the attic door at night: a black-gloved woman's left hand snatches a folded letter with a red wax seal out "
              "of the big enforcer's leather-gloved hand, his crimson tabard and chainmail behind, lantern light, rain")]),
 (12, 't2', 10, [
  ('l01', ['maren'], "night: Maren steps out of a doorway into the rain-soaked street, coat collar turned up, lantern raised in "
              "her bare right hand, black-gloved left hand clenched, determined"),
  ('l02', ['maren'], "night, from behind: Maren walks up a long wet cobbled street toward the castle glowing on the hill at its "
              "end, her lantern swinging, rain falling, crimson banners on the walls"),
  ('l03', ['maren'], "night, a high wide crane shot: a small lone figure with a lantern on a long rain-soaked street leading up to "
              "the lit castle on the hill, the whole city dark around her, fog")]),
]

shots = []
for sec, take, dur, items in SECTIONS:
  for sid, who, scene in items:
    shots.append({'id': sid, 'section': sec, 'who': who, 'scene': scene})
board = {'id': 'noire-v5', 'live': False, 'style': STYLE, 'cast': CAST, 'shots': shots,
         'sections': [{'n': s, 'take': t, 'dur': d, 'shots': [i[0] for i in it]} for s, t, d, it in SECTIONS]}
json.dump(board, open('painted/96-noire-v5.json', 'w'), indent=1)
print(len(shots), 'stills,', sum(s[2] for s in SECTIONS), 's of shots')
