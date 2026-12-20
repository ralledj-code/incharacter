import fs from 'fs';
const [,, model, promptFile, out] = process.argv;
const body = { contents: [{ role: 'user', parts: [{ text: fs.readFileSync(promptFile, 'utf8') }] }],
  generationConfig: { responseModalities: ['AUDIO', 'TEXT'] } };
const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`, { method: 'POST',
  headers: { 'x-goog-api-key': process.env.GEMINI_API_KEY, 'content-type': 'application/json' }, body: JSON.stringify(body) });
const j = await r.json();
if (!r.ok) { console.log(JSON.stringify(j).slice(0, 800)); process.exit(1); }
let n = 0;
for (const p of j.candidates?.[0]?.content?.parts || []) {
  if (p.inlineData) { const ext = p.inlineData.mimeType.includes('mpeg') ? 'mp3' : p.inlineData.mimeType.includes('wav') ? 'wav' : 'bin';
    fs.writeFileSync(`${out}.${ext}`, Buffer.from(p.inlineData.data, 'base64')); console.log('audio', p.inlineData.mimeType, `${out}.${ext}`); n++; }
  else if (p.text) console.log('text:', p.text.slice(0, 600));
}
console.log('usage', JSON.stringify(j.usageMetadata));
