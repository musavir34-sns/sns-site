// Performans ölçümü için yerel sunucu: GitHub Pages gibi metin dosyalarını gzip ile sunar (python http.server sıkıştırmaz).
// Kullanım: node araclar/ui010_sunucu.js <kök> <port>
const http = require('http'), fs = require('fs'), path = require('path'), zlib = require('zlib');
const KOK = path.resolve(process.argv[2]), PORT = +process.argv[3], bellek = new Map();
const TUR = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.ico': 'image/x-icon', '.pdf': 'application/pdf', '.webmanifest': 'application/manifest+json', '.xml': 'application/xml', '.txt': 'text/plain; charset=utf-8' };
http.createServer((q, y) => {
  let d = path.join(KOK, decodeURIComponent(q.url.split('?')[0])); if (d.endsWith(path.sep)) d += 'index.html';
  if (!d.startsWith(KOK)) { y.writeHead(403).end(); return; }
  if (!bellek.has(d)) { if (!fs.existsSync(d) || fs.statSync(d).isDirectory()) { y.writeHead(404).end(); return; } const u = path.extname(d), ham = fs.readFileSync(d), s = /html|js|css|json|svg|xml|txt|webmanifest/.test(u); bellek.set(d, [s ? zlib.gzipSync(ham) : ham, { 'Content-Type': TUR[u] || 'application/octet-stream', ...(s ? { 'Content-Encoding': 'gzip' } : {}) }]); }
  const [g, b] = bellek.get(d); y.writeHead(200, { ...b, 'Content-Length': g.length, 'Cache-Control': 'max-age=600' }).end(g);
}).listen(PORT, '127.0.0.1');
