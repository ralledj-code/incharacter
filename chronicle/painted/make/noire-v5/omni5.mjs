// Alaron Noire v5: one Omni reference_to_video clip per section (stills as references, timed hard cuts).
//   cd chronicle && node <V>/omni5.mjs <V> [section numbers...] [--force]
import fs from 'node:fs';
import sharp from 'sharp';
const args = process.argv.slice(2), force = args.includes('--force'), [V, ...only] = args.filter((a) => a !== '--force');
const TL = JSON.parse(fs.readFileSync(V + '/timeline.json')), B = JSON.parse(fs.readFileSync('painted/96-noire-v5.json'));
const SC = Object.fromEntries(B.shots.map((s) => [s.id, s])); fs.mkdirSync(V + '/clips', { recursive: true });
const H = { 'x-goog-api-key': process.env.GEMINI_API_KEY, 'content-type': 'application/json' }, API = 'https://generativelanguage.googleapis.com/v1beta';
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const WHO = { maren_bare: 'Maren (the dark-haired woman in the brown leather coat, both hands bare)', maren: 'Maren (the dark-haired woman in the brown leather coat)', aldraik: 'Aldraik (the short, very fat bald man with the waxed moustache and furs)',
  pressman: 'the old pressman', enforcer: 'the big shaved-head enforcer in the crimson tabard' };
function prompt(sec) {
  const beats = sec.cuts.map((c, i) => { const s = SC[c.id], who = s.who.map((w) => WHO[w]).join(' and ');
    return `(${c.a.toFixed(1)}-${c.b.toFixed(1)}s) ${i ? 'Hard cut to: ' : ''}${who ? who + '. ' : ''}${s.scene}. Action: ${c.motion}.`; }).join(' ');
  return 'Unreal Engine 5 game cinematic, high-end real-time 3D render, realistic materials and lighting, rain, volumetric fog, smooth cinematic camera, realistic motion and physics. ' +
    'Each reference image is one shot of this sequence, in order: start each shot on its reference image and keep every face, costume, prop and place exactly as in the references; only the people described appear, nobody else; adults only; no text, no letters, no subtitles. ' +
    'Hard cuts exactly at the times given, each shot fills its slot. Sound: only natural ambient sound effects of the scene (rain, fire, footsteps, wood, metal), no music, no speech, no voices. Beats: ' + beats;
}
async function gen(sec, p) {
  const refs = await Promise.all(sec.cuts.map(async (c) => (await sharp(`painted/96-noire-v5/raw/${c.id}.png`).resize(1920, 1080, { fit: 'inside' }).jpeg({ quality: 90 }).toBuffer()).toString('base64')));
  const body = { model: 'gemini-omni-1.2-flash', background: true, input: [...refs.map((data) => ({ type: 'image', data, mime_type: 'image/jpeg' })), { type: 'text', text: p }],
    response_modalities: ['video'], response_format: { type: 'video', duration: `${sec.dur}s`, resolution: '720p', aspect_ratio: '16:9' }, generation_config: { video_config: { task: 'reference_to_video' } } };
  let r = await fetch(`${API}/interactions`, { method: 'POST', headers: H, body: JSON.stringify(body) });
  let j = await r.json(); if (!r.ok) return { err: r.status + ' ' + JSON.stringify(j).slice(0, 300) };
  for (let i = 0; i < 150 && !/completed|failed|cancel/i.test(j.status || ''); i++) { await sleep(8000); j = await (await fetch(`${API}/interactions/${j.id}`, { headers: H })).json(); }
  let found = null; (function walk(o) { if (!o || typeof o !== 'object' || found) return; if ((o.type === 'video' || /video/.test(o.mime_type || '')) && o.data) { found = o; return; } Object.values(o).forEach(walk); })(j.outputs || j.steps || j);
  return found ? { data: Buffer.from(found.data, 'base64'), tokens: j.usage?.total_output_tokens } : { err: j.status + ' ' + JSON.stringify(j.errors || j.error || '').slice(0, 300) };
}
const CALM = ' Keep it tasteful: no gore, no blood spray, the attacker stays a dark silhouette.';
const todo = TL.filter((s) => (!only.length || only.includes(String(s.n))) && (force || !fs.existsSync(`${V}/clips/s${String(s.n).padStart(2, '0')}.mp4`)));
let next = 0, tokens = 0;
async function worker() {
  while (next < todo.length) {
    const sec = todo[next++], id = 's' + String(sec.n).padStart(2, '0'), p = prompt(sec);
    fs.writeFileSync(`${V}/clips/${id}.prompt.txt`, p);
    let res = await gen(sec, p);
    if (!res.data) { console.log(id, 'failed:', res.err, '-> retry calmer'); res = await gen(sec, p + CALM); }
    if (!res.data) { console.log(id, 'FAILED twice:', res.err); continue; }
    fs.writeFileSync(`${V}/clips/${id}.mp4`, res.data); tokens += res.tokens || 0; console.log(id, 'ok', sec.dur + 's', 'tokens', res.tokens);
  }
}
await Promise.all(Array.from({ length: Math.min(4, todo.length) }, worker));
console.log('done; output tokens', tokens, '≈ $' + (tokens * 12 / 1e6).toFixed(2));
