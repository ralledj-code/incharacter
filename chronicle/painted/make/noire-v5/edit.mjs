// image edit with Gemini Pro: node edit.mjs <in> "<instruction>" <out.png|jpg>
import fs from 'fs'; import sharp from 'sharp';
const [,, inp, instr, out] = process.argv;
const data = (await sharp(inp).jpeg({ quality: 92 }).toBuffer()).toString('base64');
for (let k = 0; k < 4; k++) {
  const r = await fetch('https://generativelanguage.googleapis.com/v1beta/models/gemini-3-pro-image:generateContent', { method: 'POST',
    headers: { 'x-goog-api-key': process.env.GEMINI_API_KEY, 'content-type': 'application/json' },
    body: JSON.stringify({ contents: [{ role: 'user', parts: [{ text: 'Edit this image. ' + instr + ' Change nothing else: same composition, framing, lighting, style and every other detail. 16:9, no borders, no text.' }, { inlineData: { mimeType: 'image/jpeg', data } }] }],
      generationConfig: { responseModalities: ['IMAGE', 'TEXT'], imageConfig: { aspectRatio: '16:9', imageSize: '2K' } } }) });
  const j = await r.json(); const p = (j.candidates?.[0]?.content?.parts || []).find((x) => x.inlineData);
  if (p) { const b = Buffer.from(p.inlineData.data, 'base64'); if (out.endsWith('.jpg')) await sharp(b).jpeg({ quality: 92 }).toFile(out); else fs.writeFileSync(out, b); console.log('ok', out); process.exit(0); }
  console.log('retry', r.status, JSON.stringify(j).slice(0, 200));
}
process.exit(1);
