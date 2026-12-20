import fs from 'fs';
const V = process.argv[2]; const L = JSON.parse(fs.readFileSync(V + '/lines.json'));
const take = {1:'t1',2:'t1',3:'t1',4:'t1',5:'t2',6:'t1',7:'t1',8:'t0',9:'t1',10:'t0',11:'t0',12:'t2'};
const H = { 'x-goog-api-key': process.env.GEMINI_API_KEY, 'content-type': 'application/json' };
const out = {};
await Promise.all(L.map(async (line, i) => {
  const n = String(i + 1).padStart(2, '0'), f = `${V}/voice/intro2_${n}_${take[i + 1]}.wav`;
  const parts = [{ text: `Forced alignment. The audio says exactly: "${line}". Split it into its sentences/phrases (split at each full stop, question mark or comma). For each phrase give the start and end time in SECONDS as decimal numbers (e.g. 3.42, never minutes:seconds), measured from the start of the audio. JSON only: [{"text":"...","start":0.0,"end":0.0}]` },
    { inlineData: { mimeType: 'audio/wav', data: fs.readFileSync(f).toString('base64') } }];
  const r = await fetch('https://generativelanguage.googleapis.com/v1beta/models/gemini-3.1-pro-preview:generateContent', { method: 'POST', headers: H,
    body: JSON.stringify({ contents: [{ role: 'user', parts }], generationConfig: { responseMimeType: 'application/json' } }) });
  const j = await r.json(); out[n] = { take: take[i + 1], file: f, phrases: JSON.parse(j.candidates[0].content.parts.map(p => p.text || '').join('')) };
}));
fs.writeFileSync(V + '/align.json', JSON.stringify(out, null, 1));
for (const n of Object.keys(out).sort()) console.log(n, out[n].phrases.map(p => `${p.start.toFixed(1)}-${p.end.toFixed(1)} ${p.text.slice(0, 22)}`).join(' | '));
