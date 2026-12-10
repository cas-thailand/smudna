// สมุดนาข้าว: ให้เปิดแอปได้แม้ไม่มีสัญญาณ (ใช้ไฟล์ล่าสุดที่เคยโหลด) และดึงรุ่นใหม่เมื่อมีเน็ต
const CACHE = "smudna-v63";
const CORE = ["./", "index.html", "manifest.webmanifest", "field.html", "field.webmanifest", "icon-192.png", "icon-512.png", "apple-touch-icon.png", "html2pdf.bundle.min.js", "hero.webp", "hero-sm.webp", "img/prep.webp", "img/seed.webp", "img/survey.webp", "img/harvest.webp", "img/photo.webp", "img/fert.webp", "img/chem.webp", "img/drone.webp", "img/straw.webp", "img/water.webp", "img/sow.webp", "img/young.webp", "img/welcome.webp", "img/sale.webp", "img/pest.webp", "img/slip.webp", "img/store.webp", "img/hclean.webp", "img/cost.webp", "img/bg/prep1.webp", "img/bg/young1.webp", "img/bg/green1.webp", "img/bg/ripe1.webp", "img/bg/harvest1.webp", "img/bg/rest1.webp"];
self.addEventListener("install", e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE)).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener("fetch", e => {
  const r = e.request;
  if (r.method !== "GET") return;
  const u = new URL(r.url);
  const same = u.origin === self.location.origin;
  const font = /fonts\.(googleapis|gstatic)\.com$/.test(u.hostname);
  if (!same && !font) return;
  // หน้าแอป: เอาฉบับใหม่จากเน็ตก่อน ถ้าไม่มีเน็ตใช้ฉบับที่เก็บไว้
  // ไฟล์ของแอปเอง: ถามเซิร์ฟเวอร์ทุกครั้งว่ามีรุ่นใหม่ไหม (ไม่ใช้ของค้างในเบราว์เซอร์ 10 นาที)
  e.respondWith(fetch(r, same ? { cache: "no-cache" } : undefined).then(res => {
    if (res && (res.ok || res.type === "opaque")) { const cp = res.clone(); caches.open(CACHE).then(c => c.put(r, cp)); }
    return res;
  }).catch(() => caches.match(r).then(m => m || (r.mode === "navigate" ? caches.match("index.html") : undefined))));
});
