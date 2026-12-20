# section timing, cut points (section-relative seconds) and Omni motion per shot
import json
P = {
 1: (1.5, [('a01',0,3.2,'slow aerial push over the rainy rooftops toward the castle, rain falling, banners stirring, fog drifting over the harbour'),
           ('a02',3.2,7.0,'camera glides down the wet street at walking height, the carriage rolls past, hooded people hurry through the rain, lanterns sway'),
           ('a03',7.0,9.0,'the fat ringed hand drops one more gold coin onto the heavy pan, the scale tips and settles, candle flickers'),
           ('a04',9.0,11,'slow tilt up to the castle, banners whip in the wind, a flash of lightning')]),
 2: (0.5, [('b01',0,2.5,'rain falls past the warm windows, the sign sways a little, slow push toward the door'),
           ('b02',2.5,5.0,'the press arm comes down with a thump, Maren and the old pressman laugh together, sheets sway on the strings'),
           ('b03',5.0,7.0,'her ink-stained hands peel the fresh sheet off the press bed'),
           ('b04',7.0,11,'Maren lifts the sheet into the lantern light and grins, slow push in')]),
 3: (0.5, [('c01',0,3.5,'candle flame flickers, rain runs down the window, slow push in over the ledgers'),
           ('c02',3.5,6.0,'Maren leans in over the ledgers, eyes narrowing, her pencil moving'),
           ('c03',6.0,10,'the pencil circles the entry hard and the paper tears')]),
 4: (0.5, [('d02',0,2.8,'the two enforcers heave the printing press out through the door into the rain, papers fall'),
           ('d01',2.8,5.6,'Aldraik strides in laughing with his arms wide, his enforcers behind him'),
           ('d03',5.6,8.0,'the fat ringed hand tosses the coin purse onto the counter, coins spill and roll'),
           ('d04',8.0,12,'the shop sign crashes onto the cobbles in a burst of dust and splinters, Maren stands still, fists clenched')]),
 5: (0.5, [('e01',0,2.6,'the ringed hand pushes the pages into the stove, flames lick up'),
           ('e02',2.6,5.0,'the paper curls and blackens, embers float up, slow motion'),
           ('e03',5.0,8,'Aldraik watches the fire, the orange light flickering on his smug face, he smiles')]),
 6: (0.5, [('f01',0,2.2,'Maren walks down the alley with her lantern and glances back over her shoulder, rain falling'),
           ('f02',2.2,3.6,'the dark faceless shape lunges out of the shadows, fast'),
           ('f03',3.6,6.0,'Maren slams back against the wall and cries out, shoving the shadow away, the lantern falls'),
           ('f04',6.0,10,'the dropped lantern rolls slowly on the wet cobbles, its light swinging across the puddles, then settles')]),
 7: (0.5, [('g01',0,2.0,'the dark veins pulse slowly around the bite, candle flickers'),
           ('g02',2.0,4.6,'the black glove slides over the wounded hand, hiding the veins'),
           ('g03',4.6,8,'Maren flexes the gloved fingers once and stares at them, grim')]),
 8: (0.5, [('h01',0,3.3,'guards with torches shove the bitten through the gate into the mud, rain hissing on the torches'),
           ('h02',3.3,5.7,'the heavy gate slams shut behind the kneeling man, the torchlight gap vanishes'),
           ('h03',5.7,8.2,'on the far hill the hunched figure slowly turns its head toward the city, rain sweeping across'),
           ('h04',8.2,13,'the pig-faced beast-man breathes steam and snarls, slow push in on its human eyes')]),
 9: (0.5, [('i01',0,1.8,'slow push into the gaudy hall, chandelier glittering'),
           ('i02',1.8,3.4,'the fat fingers turn the little vial in the light, the pale liquid glints'),
           ('i03',3.4,8,'Aldraik grins wider behind the vial, slow push in')]),
 10: (0.5, [('j02',0,2.4,'her fingers count the few coins one by one on the crate'),
            ('j01',2.4,5.0,'Maren sits hunched on the bed edge, rain running down the skylight, the candle gutters'),
            ('j03',5.0,10,'she grips her twitching gloved hand, breathing hard, very slow push in')]),
 11: (0.5, [('k01',0,2.5,'the door shakes under three heavy knocks, the shadow under the door shifts'),
            ('k02',2.5,4.6,'the big enforcer holds out the sealed letter, rain dripping from him'),
            ('k03',4.6,7.0,'Maren stares at the red seal, her face hardening'),
            ('k04',7.0,10,'her gloved hand snatches the letter, the lantern light swings')]),
 12: (0.5, [('l01',0,3.0,'Maren steps out into the rain and turns up her collar, lantern raised'),
            ('l02',3.0,6.5,'she walks away up the street toward the castle, the lantern swinging, camera follows from behind'),
            ('l03',6.5,10,'camera rises high above the street, her small lantern light moving toward the glowing castle, rain falling')]),
}
b = json.load(open('/home/user/incharacter/chronicle/painted/96-noire-v5.json'))
t = 0.0; out = []
for s in b['sections']:
  vo, cuts = P[s['n']]
  assert abs(cuts[-1][2] - s['dur']) < 1e-6 and sorted(c[0] for c in cuts) == sorted(s['shots']), s['n']
  out.append({'n': s['n'], 't0': t, 'dur': s['dur'], 'take': s['take'], 'vo': t + vo, 'cuts': [{'id': c[0], 'a': c[1], 'b': c[2], 'motion': c[3]} for c in cuts]})
  t += s['dur']
json.dump(out, open('/tmp/claude-0/-home-user-incharacter/4c6fe062-92b2-561a-8920-c5007bb528dc/scratchpad/v5/timeline.json', 'w'), indent=1)
print('shots end at', t)
