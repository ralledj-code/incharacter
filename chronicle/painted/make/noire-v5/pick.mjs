import fs from 'fs';
const V = process.argv[2]; const L = JSON.parse(fs.readFileSync(V + '/lines.json'));
const H = { 'x-goog-api-key': process.env.GEMINI_API_KEY, 'content-type': 'application/json' };
const out = {};
await Promise.all(L.map(async (line, i) => {
  const n = String(i + 1).padStart(2, '0'); const parts = [{ text: `Three voice takes (A, B, C) of the same narration line for a dark noir game intro. The narrator is Maren, a bitter, dry, tired woman in her thirties. Script line: "${line}"\nFor each take: does it say exactly the script words (list any wrong, missing or garbled words, odd pronunciations, glitches, clicks or cut-offs)? How natural and in character is the delivery (1-10)? Then pick the best take. Answer JSON only: {"A":{"errors":"","score":0},"B":{...},"C":{...},"best":"A|B|C","why":""}` }];
  for (const t of [0, 1, 2]) { parts.push({ text: 'Take ' + 'ABC'[t] + ':' }); parts.push({ inlineData: { mimeType: 'audio/wav', data: fs.readFileSync(`${V}/voice/intro2_${n}_t${t}.wav`).toString('base64') } }); }
  for (let k = 0; k < 3; k++) { try {
    const r = await fetch('https://generativelanguage.googleapis.com/v1beta/models/gemini-3.1-pro-preview:generateContent', { method: 'POST', headers: H,
      body: JSON.stringify({ contents: [{ role: 'user', parts }], generationConfig: { responseMimeType: 'application/json' } }) });
    const j = await r.json(); out[n] = JSON.parse(j.candidates[0].content.parts.map(p => p.text || '').join('')); break; } catch (e) { console.error(n, e.message); } }
}));
fs.writeFileSync(V + '/picks.json', JSON.stringify(out, null, 1));
for (const n of Object.keys(out).sort()) { const o = out[n]; console.log(n, o.best, ['A','B','C'].map(x => `${x}${o[x].score}${o[x].errors ? '!' + o[x].errors.slice(0, 70) : ''}`).join(' | '), '::', o.why.slice(0, 90)); }
