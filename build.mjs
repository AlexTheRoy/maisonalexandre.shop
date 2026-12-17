// Copies the static site into public/ for Vercel (build command: node build.mjs, output: public).
import fs from 'node:fs';
fs.rmSync('public', { recursive: true, force: true });
fs.mkdirSync('public/img', { recursive: true });
fs.copyFileSync('index.html', 'public/index.html');
for (const f of fs.readdirSync('img')) fs.copyFileSync('img/' + f, 'public/img/' + f);
console.log('built public/ with ' + fs.readdirSync('public/img').length + ' images');
