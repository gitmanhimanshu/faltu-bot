/* Bhaag aur Teer, dono games ka saanjha hissa: characters, scene, awaaz, naap aur frame. Har page apna G, KAB, khiladiX, step, draw, demoKhelo aur ankDikhao banata hai. */
const $ = id => document.getElementById(id), cv = $("road"), c = cv.getContext("2d", { alpha:false });
const pick = l => l[Math.floor(Math.random() * l.length)], rnd = (a, b) => a + Math.random() * (b - a), clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const thaila = l => { let b = []; return () => { if (!b.length) b = l.slice().sort(() => Math.random() - .5); return b.pop(); }; };
const DEMO = new URLSearchParams(location.search).has("demo"); let demoRuka = false; // landing page par apne aap khelta hua game
const calm = matchMedia("(prefers-reduced-motion:reduce)").matches;
const yaad = { get(k) { try { return localStorage.getItem("faltu_" + k); } catch { return null; } }, set(k, v) { try { v == null ? localStorage.removeItem("faltu_" + k) : localStorage.setItem("faltu_" + k, v); } catch {} } };

/* ---------- Kaun kaun ---------- */
const LOG = [
  { id:"dean", naam:"College ke Dean", skin:"#d9a074", hair:"#22180f", shirt:"#34456e", pant:"#2a3350", shoe:"#1d1d1d", specs:1, mooch:4, tie:"#d2301c", bullet:"#d2301c" },
  { id:"bot", naam:"Faltu Bot", robot:1, skin:"#17695d", shirt:"#0f4c43", pant:"#2a2f2d", shoe:"#ffc83d" },
  { id:"beta", naam:"Sharma ji ka beta", skin:"#e5aa7b", hair:"#22180f", shirt:"#fff", pant:"#2d4a8a", shoe:"#1d1d1d", specs:1, tie:"#b92d1c", bag:"#e2822f" },
  { id:"dulha", naam:"Bhaaga hua dulha", skin:"#d99a6a", hair:"#22180f", shirt:"#f6dfa4", pant:"#dcc48c", shoe:"#b92d1c", pagdi:"#c4203b", mooch:1, long:1 },
  { id:"didi", naam:"Gym wali didi", skin:"#edb98c", hair:"#3a1d12", shirt:"#e8467c", pant:"#33245c", shoe:"#35c4b5", choti:1, band:"#35c4b5" },
  { id:"chacha", naam:"Mooch wale chacha", skin:"#c98a5b", hair:"#8a8a86", shirt:"#eef0e6", pant:"#5a7fb8", shoe:"#6b4326", mooch:2, topi:"#7a3fa0", long:1 },
  { id:"pehelwan", naam:"Pehelwan ji", skin:"#c17f4f", hair:"#22180f", shirt:"#c17f4f", pant:"#c17f4f", shoe:"#c17f4f", langot:"#d2301c", mooch:2, mota:1 }];
const PEECHE = [
  { id:"udhaar", naam:"Udhaar wale bhaiya", skin:"#c98a5b", hair:"#22180f", shirt:"#e2822f", pant:"#6b4326", shoe:"#1d1d1d", mooch:2, gussa:1, haath:"khata" },
  { id:"boss", naam:"Boss", skin:"#e0a577", hair:"#22180f", shirt:"#3b4252", pant:"#3b4252", shoe:"#1d1d1d", ganja:1, tie:"#e2452f", specs:1, gussa:1, mota:1, haath:"file" },
  { id:"kutta", naam:"Gali ka kutta", kutta:1 },
  { id:"ladke", naam:"College ke ladke", jhund:1 }];
const LADKE = [["#e0a577", "#22180f", { gussa:1, haath:"khata" }], ["#b97d4e", "#1b1512", { specs:1 }], ["#edb98c", "#3a1d12", { gussa:1, haath:"chappal" }], ["#c98a5b", "#22180f", { mooch:1 }], ["#d99a6a", "#2b1c10", { gussa:1, haath:"file" }]]
  .map(([skin, hair, aur]) => ({ skin, hair, shirt:"#ffffff", pant:"#f1f2ee", shoe:"#151515", tie:"#7a4a24", ...aur }));

const DUKAN = [["SHARMA SWEETS", "udhaar kal milega"], ["GUPTA TUITION", "fail hone ki guarantee"], ["CUTTING SALON", "baal gaye to gaye"], ["FALTU MOBILE", "hang free mein"], ["PAPPU DHABA", "makkhi alag se"], ["DR. NAKLI", "asli dawai nahi"],
  ["LOVE MARRIAGE", "bhaagne ka ticket"], ["CHAI PE CHARCHA", "kaam ki baat mana hai"], ["GYM", "sirf January mein"], ["BABA WIFI", "password: seva karo"], ["SAREE CENTRE", "pati bahar baithein"], ["PUNCTURE", "keel hum hi daalte hain"]];

/* ---------- Awaaz ---------- */
let ctx, chup = yaad.get("chup") === "1", abhi, sab = []; if (DEMO) chup = true; const buffers = {};
function jagao() { try { ctx = ctx || new (window.AudioContext || window.webkitAudioContext)(); if (ctx.state === "suspended" && G.haal !== "ruka") ctx.resume(); } catch {} }
const lao = f => buffers[f] = buffers[f] || fetch(f).then(r => { if (!r.ok) throw 0; return r.arrayBuffer(); }).then(d => new Promise((ok, no) => ctx.decodeAudioData(d, ok, no))).catch(() => { delete buffers[f]; return null; });
if (!DEMO) fetch("/sounds.json").then(r => r.json()).then(s => { sab = s.flat(); }).catch(() => {});
function sur(f1, f2, d, vol = .12, type = "square", der = 0) {
  if (chup || !ctx || ctx.state !== "running") return;
  const t = ctx.currentTime + der, o = ctx.createOscillator(), g = ctx.createGain(); o.type = type;
  o.frequency.setValueAtTime(f1, t); o.frequency.exponentialRampToValueAtTime(f2, t + d);
  g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(.001, t + d); o.connect(g).connect(ctx.destination); o.start(t); o.stop(t + d);
}
function dhadaam() { sur(170, 38, .32, .4, "triangle"); }
const awaazein = kab => KAB[kab].map(n => sab.find(f => f.includes(n))).filter(Boolean);
const lehar = new Float32Array(512);
function muh() { // awaaz jitni tez, muh utna khula. Mute ho to bhi chalta rahe
  if (abhi && abhi.kaan && abhi.kaan.getFloatTimeDomainData) { abhi.kaan.getFloatTimeDomainData(lehar); let s = 0; for (const x of lehar) s += x * x; return clamp(Math.sqrt(s / lehar.length) * 5, 0, 1); }
  return Math.abs(Math.sin(G.bolT * 13)) * (.55 + .45 * Math.sin(G.bolT * 5));
}
async function clip(f, lamba) {
  const b = await lao(f);
  if (!b || chup || document.hidden || ctx.state !== "running") return;
  bandKaro();
  const n = abhi = ctx.createBufferSource(), g = ctx.createGain(), d = b.getChannelData(0), t = ctx.currentTime; n.buffer = b;
  if (!b.vol) { let sum = 0, max = .01; for (const x of d) { sum += x * x; max = Math.max(max, Math.abs(x)); } b.vol = Math.min(.14 / Math.sqrt(sum / d.length + 1e-9), .95 / max); }
  const v = b.vol;
  g.gain.setValueAtTime(v, t); if (b.duration > lamba) { g.gain.setValueAtTime(v, t + lamba * .85); g.gain.linearRampToValueAtTime(0, t + lamba); }
  n.kaan = ctx.createAnalyser(); n.kaan.fftSize = 512; n.connect(g).connect(n.kaan).connect(ctx.destination); n.onended = () => { if (abhi === n) abhi = null; }; n.start(0, 0, lamba); G.bajaye.push(f);
}
function bandKaro() { try { abhi && abhi.stop(); } catch {} abhi = null; }

const saanche = {};
/* ---------- Naap: chaudai VW, unchai VH, zameen ZY ---------- */
let VW = 900, VH = 540, ZY = 420, S = 1, PX = 230, dpr = 1, gun = 2, VX = 450, HY = -215; // VX, HY: jahan sab lakeerein door jaakar milti hain (HY zameen se naapa)
function naap() { napa = true;
  const w = Math.max(1, innerWidth), h = Math.max(1, innerHeight), purana = PX; dpr = Math.min(devicePixelRatio || 1, gun);
  if (w > h) { VH = 540; VW = VH * w / h; ZY = 418; } else { VW = clamp(w * .85, 520, 700); VH = VW * h / w; ZY = VH * (VH > 800 ? .72 : .76); }
  PX = khiladiX(); VX = VW * .5; S = w / VW; cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr); for (const k in saanche) delete saanche[k];
  if (G.cheezein) { const d = PX - purana; for (const o of [...G.cheezein, ...G.coins, ...G.dhool, ...G.likha]) o.x += d; G.px += d; } // phone ghumane par sab saath khiske
}
let napa = false; addEventListener("resize", () => napa && naap()); // page ke pehle naap se pehle resize aaye to rukna hai

function bolo(t, d = 2) { G.bol = { t, k:G.t + d, s:G.t }; }
function likho(t, x, y, col = "#ffc83d") { G.likha.push({ t, x, y, a:0, col }); }
function dhool(x, y, n, col = "#e9dfc8") { if (calm) n = Math.min(n, 3); for (let i = 0; i < n && G.dhool.length < 90; i++) G.dhool.push({ x, y, vx:rnd(-170, 90), vy:rnd(20, 260), a:0, r:rnd(3, 8), col }); }

/* w,h: takkar ka dabba. v: apni raftaar. k: kitni der baad se aata hai */
const CHEEZ = { cone:{ w:34, h:44, k:0 }, gaddha:{ w:104, h:0, k:0 }, scooter:{ w:74, h:58, v:90, k:5 }, bhains:{ w:104, h:66, v:0, k:9 }, auto:{ w:98, h:78, v:110, k:14 }, car:{ w:136, h:60, v:150, k:20 }, chappal:{ w:44, h:20, y0:122, v:230, k:26 }, truck:{ w:176, h:98, v:90, k:34 }, jahaz:{ w:112, h:40, v:160, k:Infinity } }; // jahaz sirf rocket ke waqt
const RANG = ["#d2301c", "#2f6fb8", "#7a3fa0", "#e2822f", "#1f8a70"];
/* ---------- Drawing ---------- */
const TAU = Math.PI * 2;
const shadeYaad = {};
function shade(col, f) { // f > 0 halka, f < 0 gehra
  const key = col + f; if (shadeYaad[key]) return shadeYaad[key];
  const h = col.length === 4 ? "#" + [...col.slice(1)].map(x => x + x).join("") : col, b = f > 0 ? 255 : 0, a = Math.abs(f);
  return shadeYaad[key] = "#" + [1, 3, 5].map(i => Math.round(parseInt(h.slice(i, i + 2), 16) * (1 - a) + b * a).toString(16).padStart(2, "0")).join("");
}
const kagaz = (w, h) => { const k = document.createElement("canvas"); k.width = Math.max(1, Math.ceil(w)); k.height = Math.max(1, Math.ceil(h)); return k; };
const golian = {};
function goli(col) { // chhaya wali gend, ek baar banti hai phir chipakti hai
  if (golian[col]) return golian[col];
  const k = kagaz(128, 128), x = k.getContext("2d"), g = x.createRadialGradient(46, 40, 4, 62, 62, 66);
  g.addColorStop(0, shade(col, .34)); g.addColorStop(.5, col); g.addColorStop(1, shade(col, -.27)); x.fillStyle = g; x.beginPath(); x.arc(64, 64, 63, 0, TAU); x.fill(); return golian[col] = k;
}
function gola(k, x, y, rx, ry, col) { k.drawImage(goli(col), x - rx, y - ry, rx * 2, ry * 2); }
function gol(k, x, y, r, col) { if (r >= 5 && col !== TARE && col !== "#fff" && col !== "#1b1f1d") return gola(k, x, y, r, r, col); k.fillStyle = col; k.beginPath(); k.arc(x, y, r, 0, TAU); k.fill(); }
const dhundh = {};
function dhundhla(col) { // naram kinare wala daag: saaya aur roshni
  if (dhundh[col]) return dhundh[col]; const k = kagaz(64, 64), x = k.getContext("2d"), g = x.createRadialGradient(32, 32, 2, 32, 32, 32), [a, b, d] = [1, 3, 5].map(i => parseInt(col.slice(i, i + 2), 16));
  g.addColorStop(0, `rgba(${a},${b},${d},1)`); g.addColorStop(.45, `rgba(${a},${b},${d},.6)`); g.addColorStop(1, `rgba(${a},${b},${d},0)`); x.fillStyle = g; x.fillRect(0, 0, 64, 64); return dhundh[col] = k;
}
function saaya(x, w, a = .55, y = 4) { c.globalAlpha = a; c.drawImage(dhundhla("#000000"), x - w, y - w * .17, w * 2, w * .34); c.globalAlpha = 1; }
function dabba(k, x, y, w, h, r, col) {
  k.fillStyle = col; r = Math.min(r, w / 2, h / 2); if (!(r > 0)) return k.fillRect(x, y, w, h);
  k.beginPath(); k.moveTo(x + r, y); k.arcTo(x + w, y, x + w, y + h, r); k.arcTo(x + w, y + h, x, y + h, r); k.arcTo(x, y + h, x, y, r); k.arcTo(x, y, x + w, y, r); k.closePath(); k.fill();
}
function khada(k, col, y0, y1) { const g = k.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, shade(col, .32)); g.addColorStop(.35, col); g.addColorStop(1, shade(col, -.38)); return g; } // gaadi ki chamak
function aada(k, col, x0, x1) { const g = k.createLinearGradient(x0, 0, x1, 0); g.addColorStop(0, shade(col, -.3)); g.addColorStop(.55, col); g.addColorStop(.75, shade(col, .22)); g.addColorStop(1, shade(col, -.12)); return g; } // gol dhad
function rekha(k, pts, w, col) { k.strokeStyle = col; k.lineWidth = w; k.lineCap = k.lineJoin = "round"; k.beginPath(); pts.forEach((p, i) => i ? k.lineTo(...p) : k.moveTo(...p)); k.stroke(); }
function ang(k, x, y, a, b, l, w, col, sira, r) { // haath ya pair: do hisse
  const x1 = x + Math.sin(a) * l, y1 = y + Math.cos(a) * l, x2 = x1 + Math.sin(b) * l, y2 = y1 + Math.cos(b) * l;
  rekha(k, [[x, y], [x1, y1], [x2, y2]], w, shade(col, -.3)); const q = w * .13; rekha(k, [[x + q, y - q], [x1 + q, y1 - q], [x2 + q, y2 - q]], w * .66, col); if (sira) { k.fillStyle = sira; k.beginPath(); k.ellipse(x2 + (r > 5 ? 3 : 0), y2, r > 5 ? r + 2 : r, r > 5 ? r * .7 : r, 0, 0, TAU); k.fill(); } return [x2, y2];
}
const TARE = "#1d1d1d";
function bolteHonth(k, x, y, honth) { // cartoon muh, photo wale face par bhi yahi
  const o = G.muh, h = 1.6 + o * 8.5, w = 8.5 - o * 1.8;
  if (honth) { k.fillStyle = "#c4483a"; k.beginPath(); k.ellipse(x, y, w + 2.4, h + 2.4, 0, 0, TAU); k.fill(); }
  k.save(); k.beginPath(); k.ellipse(x, y, w, h, 0, 0, TAU); k.clip(); k.fillStyle = "#5c130d"; k.fillRect(x - 12, y - 12, 24, 24);
  if (o > .2) { k.fillStyle = "#fff"; k.fillRect(x - 12, y - h, 24, 1.2 + o * 2); gol(k, x, y + h + 2, 6, "#e8697a"); } k.restore();
}
function chehra(k, L, mood) { // origin: sir ka beech, radius 24
  if (mood === "hit") { for (const x of [-3, 12]) { rekha(k, [[x - 4, -7], [x + 4, 1]], 2.6, TARE); rekha(k, [[x + 4, -7], [x - 4, 1]], 2.6, TARE); } k.fillStyle = "#7a1d14"; k.beginPath(); k.ellipse(6, 12, 6, 5, 0, 0, TAU); k.fill(); }
  else {
    for (const x of [-3, 12]) { gol(k, x, -3, 5.6, "#fff"); gol(k, x + 1.8, -3, 2.7, TARE); }
    if (L.gussa) { rekha(k, [[-9, -13], [1, -9]], 3, TARE); rekha(k, [[17, -13], [8, -9]], 3, TARE); } else { rekha(k, [[-7, -12], [0, -13]], 2.4, L.hair || TARE); rekha(k, [[9, -13], [16, -12]], 2.4, L.hair || TARE); }
    if (mood === "bol") bolteHonth(k, 6, L.mooch ? 14 : 11);
    else if (mood === "hawa") { k.fillStyle = "#7a1d14"; k.beginPath(); k.ellipse(6, 12, 4.5, 6, 0, 0, TAU); k.fill(); }
    else if (L.gussa) { dabba(k, -3, 8, 18, 8, 3, "#7a1d14"); dabba(k, -1, 8, 14, 3, 1, "#fff"); }
    else { k.fillStyle = "#7a1d14"; k.beginPath(); k.arc(6, 8, mood === "khush" ? 9 : 7, 0, Math.PI); k.fill(); }
  }
  if (L.specs) { k.strokeStyle = TARE; k.lineWidth = 2.4; for (const x of [-3, 12]) { k.beginPath(); k.arc(x, -3, 7.4, 0, TAU); k.stroke(); } }
  if (L.bindi) gol(k, 5, -14, 2.4, "#d2301c");
  if (L.mooch > 3) { k.fillStyle = L.hair; for (const u of [1, -1]) { k.save(); k.translate(6, 4); k.scale(u, 1); k.beginPath(); k.moveTo(-1, 0); k.quadraticCurveTo(9, -5, 16, 2); k.quadraticCurveTo(22, 4, 23, -8); k.quadraticCurveTo(30, 7, 18, 11); k.quadraticCurveTo(7, 13, -1, 6); k.fill(); k.restore(); } } // badi si, kone upar ghoome hue
  else if (L.mooch) { const m = L.mooch; k.fillStyle = L.hair; k.beginPath(); k.moveTo(6, 5); k.quadraticCurveTo(14, 1, 16 + m * 3, 9 - m * 2); k.quadraticCurveTo(13, 11, 6, 8); k.quadraticCurveTo(-1, 11, -4 - m * 3, 9 - m * 2); k.quadraticCurveTo(-2, 1, 6, 5); k.fill(); }
}
function sir(k, L, mood, img) { sirBanao(k, L, mood, img); if (!L.robot) k.drawImage(chamak(), -25, -25, 50, 50); }
let chamakYaad;
function chamak() { // poore sir par ek hi roshni, photo par bhi: gol lagta hai
  if (chamakYaad) return chamakYaad; const k = kagaz(100, 100), x = k.getContext("2d"); x.beginPath(); x.arc(50, 50, 49, 0, TAU); x.clip();
  let g = x.createRadialGradient(58, 40, 18, 50, 50, 50); g.addColorStop(0, "rgba(0,0,0,0)"); g.addColorStop(.7, "rgba(40,10,0,.03)"); g.addColorStop(1, "rgba(40,10,0,.24)"); x.fillStyle = g; x.fillRect(0, 0, 100, 100);
  g = x.createRadialGradient(62, 22, 1, 62, 22, 22); g.addColorStop(0, "rgba(255,255,255,.38)"); g.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = g; x.fillRect(0, 0, 100, 100); return chamakYaad = k;
}
function sirBanao(k, L, mood, img) {
  if (L.robot) {
    rekha(k, [[0, -24], [0, -35]], 3, "#1d2b27"); gol(k, 0, -37, 5, "#ffc83d");
    dabba(k, -32, -29, 54, 50, 13, shade(L.skin, -.45)); dabba(k, -27, -26, 54, 50, 13, khada(k, L.skin, -26, 24)); dabba(k, -31, -8, 6, 16, 3, "#ffc83d"); dabba(k, 25, -8, 6, 16, 3, "#ffc83d");
    if (img) { k.save(); k.beginPath(); k.rect(-22, -21, 44, 40); k.clip(); k.drawImage(img, -24, -25, 48, 48); k.restore(); if (mood === "bol") bolteHonth(k, 0, 10, 1); if (mood === "hit") tareGhumo(k); return; }
    dabba(k, -21, -19, 42, 36, 9, "#fffaf0"); k.save(); k.translate(-4, 0); k.scale(.95, .95); chehra(k, { hair:"#0f4c43" }, mood); k.restore(); return;
  }
  if (L.choti) { k.fillStyle = L.hair; k.beginPath(); k.ellipse(-27, 2 + Math.sin(G.t * 14) * 3, 8, 17, .5, 0, TAU); k.fill(); }
  if (L.juda) gol(k, -23, -13, 11, L.hair);
  if (!L.ganja) gol(k, -2, -4, 26, L.hair); else { gol(k, -20, 2, 9, L.hair); }
  gol(k, 0, 0, 24, L.skin);
  if (img) { k.save(); k.beginPath(); k.arc(0, 0, 23.5, 0, TAU); k.clip(); k.drawImage(img, -24, -24, 48, 48); k.restore(); if (mood === "bol") bolteHonth(k, 0, 13, 1); if (mood === "hit") tareGhumo(k); }
  else { gol(k, -17, 3, 5, L.skin); if (!L.ganja && !L.pagdi && !L.topi) { k.save(); k.beginPath(); k.arc(0, 0, 24.5, 0, TAU); k.clip(); k.fillStyle = L.hair; k.beginPath(); k.ellipse(-4, -23, 27, 11, -.1, 0, TAU); k.fill(); k.restore(); } chehra(k, L, mood); }
  if (L.band) { k.save(); k.beginPath(); k.arc(0, 0, 25, 0, TAU); k.clip(); k.fillStyle = L.band; k.fillRect(-26, -21, 52, 6); k.restore(); }
  if (L.topi) { k.fillStyle = aada(k, L.topi, -26, 24); k.beginPath(); k.arc(-1, -11, 25, Math.PI, TAU); k.fill(); dabba(k, -27, -14, 54, 7, 3, "#55287a"); gol(k, -1, -37, 6, "#ffc83d"); }
  if (L.pagdi) { gola(k, 0, -21, 28, 14, L.pagdi); rekha(k, [[-24, -18], [0, -27], [24, -18]], 3, "#ffc83d"); rekha(k, [[4, -30], [9, -47]], 4, "#ffc83d"); gol(k, 4, -27, 4.5, "#fff"); }
}
function tareGhumo(k) { for (let i = 0; i < 4; i++) { const a = G.t * 7 + i * TAU / 4; gol(k, Math.cos(a) * 30, -28 + Math.sin(a) * 7, 4, "#ffc83d"); } }

function insaan(k, L, ph, { hawa = 0, mood = "", img = null, bike = 0, haath = 1 } = {}) { // origin: pair ke neeche, y upar ki taraf minus
  if (L.kutta) return kutta(k, ph);
  if (bike) return bulletWala(k, L, hawa, mood, img);
  const s = Math.sin(ph), s2 = Math.sin(ph + Math.PI), up = hawa ? 0 : Math.abs(Math.cos(ph)) * 4, m = L.mota ? 1.35 : 1;
  k.save(); k.translate(0, -up);
  const pair = a => { const t = hawa ? (a > 0 ? 1.1 : -.7) : a; ang(k, 0, -34, t * .9, t * .9 - (hawa ? 1.2 : .35 + Math.max(0, -a) * .9), 15, 10 * (L.mota ? 1.15 : 1), L.pant, L.shoe, 6.5); };
  if (haath) ang(k, -2, -58, s * 1.1, s * 1.1 + .9, 12, 8, L.robot ? "#2a2f2d" : L.shirt, L.skin, 5);
  pair(s2 || -1);
  pair(hawa ? 1 : s);
  if (L.bag) dabba(k, -24, -62, 14, 27, 5, khada(k, L.bag, -62, -35));
  dabba(k, -12 * m, -65, 24 * m, L.saree ? 45 : L.long ? 41 : 33, 9, aada(k, L.shirt, -12 * m, 12 * m));
  if (L.saree) rekha(k, [[-11, -28], [9, -62]], 7, L.saree);
  if (L.langot) { dabba(k, -12 * m, -41, 24 * m, 11, 4, L.langot); rekha(k, [[-6, -54], [8, -54]], 2, "#9a5f35"); }
  if (L.tie) { k.fillStyle = L.tie; k.beginPath(); k.moveTo(4, -64); k.lineTo(8, -44); k.lineTo(3, -39); k.lineTo(-1, -44); k.fill(); }
  if (L.robot) { dabba(k, -7, -56, 14, 10, 3, "#ffc83d"); }
  if (L.id === "dulha") for (let i = 0; i < 4; i++) gol(k, 5, -58 + i * 9, 2.2, "#b27f00");
  k.save(); k.translate(1, -84); k.rotate(hawa ? -.1 : Math.sin(ph * 2) * .05); sir(k, L, mood, img); k.restore();
  if (!haath) return k.restore(); // teer wale game mein haath alag bante hain
  const up2 = L.haath || hawa || mood === "khush";
  const [hx, hy] = L.haath ? ang(k, 3, -59, 1.6 + s * .25, 2 + s * .4, 17, 8, L.shirt, L.skin, 5) : up2 ? ang(k, 3, -59, 1.9, 2.8, 12, 8, L.robot ? "#2a2f2d" : L.shirt, L.skin, 5) : ang(k, 3, -59, s2 * 1.1, s2 * 1.1 + 1, 12, 8, L.robot ? "#2a2f2d" : L.shirt, L.skin, 5);
  if (L.haath) { k.save(); k.translate(hx, hy); k.rotate(.5 + s * .4); if (L.haath === "chappal") chappal(k); if (L.haath === "file") { dabba(k, -4, -26, 22, 28, 2, "#e8d49a"); dabba(k, 0, -20, 14, 3, 1, "#b92d1c"); } if (L.haath === "khata") { dabba(k, -4, -26, 20, 27, 2, "#b92d1c"); dabba(k, 0, -21, 12, 8, 1, "#fffaf0"); } k.restore(); }
  k.restore();
}
function bulletWala(k, L, hawa, mood, img) { // bike par baitha: dhug dhug se hilta hai, hawa mein agla pahiya upar
  const R = 14, a = G.scroll / R, laal = khada(k, L.bullet, -50, -24), steel = "#cfd3cf", kaala = "#1b1f1d";
  k.save(); if (hawa) { k.translate(-6, -4); k.rotate(-.2); } else k.translate(0, Math.sin(G.t * 38) * .8);
  for (const x of [-29, 31]) { gol(k, x, -R, R, kaala); gol(k, x, -R, R * .66, steel); gol(k, x, -R, R * .5, "#57635d"); for (let i = 0; i < 3; i++) { const b = a + i * Math.PI / 3, p = Math.cos(b) * R * .6, q = Math.sin(b) * R * .6; rekha(k, [[x - p, -R - q], [x + p, -R + q]], 1.4, steel); } gol(k, x, -R, 3, steel); }
  rekha(k, [[31, -R], [22, -48]], 5, steel); rekha(k, [[-29, -R], [-4, -18], [14, -20], [21, -42]], 5, kaala); // chimta aur dhaancha
  k.strokeStyle = L.bullet; k.lineWidth = 5; k.lineCap = "round"; for (const [x, s, e] of [[-29, 3.3, 5.6], [31, 3.7, 5.7]]) { k.beginPath(); k.arc(x, -R, R + 3, s, e); k.stroke(); }
  dabba(k, -13, -27, 24, 17, 4, "#8f9793"); for (let i = 0; i < 4; i++) rekha(k, [[-10, -24 + i * 3.4], [8, -24 + i * 3.4]], 1.4, "#57635d"); gol(k, 2, -11, 6, steel);
  rekha(k, [[4, -10], [-14, -7], [-44, -9]], 6, steel); gol(k, -46, -9, 2.6, kaala); // silencer
  dabba(k, -34, -39, 34, 8, 4, kaala); k.fillStyle = laal; k.beginPath(); k.moveTo(-3, -31); k.quadraticCurveTo(-3, -43, 10, -43); k.quadraticCurveTo(23, -43, 22, -32); k.quadraticCurveTo(10, -26, -3, -31); k.fill(); rekha(k, [[2, -35], [18, -36]], 2, "#ffc83d"); dabba(k, -24, -29, 13, 12, 3, laal);
  gol(k, 27, -47, 7, kaala); gol(k, 30, -47, 5.4, "#fff6c9"); rekha(k, [[22, -48], [17, -57]], 4, steel);
  if (!L.skin) return k.restore(); // khaali Bullet
  // sawaar
  rekha(k, [[-9, -38], [9, -31], [3, -13]], 11, L.pant); dabba(k, -2, -15, 17, 8, 4, L.shoe);
  k.save(); k.translate(-9, 0); dabba(k, -13, -67, 27, 33, 9, aada(k, L.shirt, -13, 14)); k.fillStyle = L.tie; k.beginPath(); k.moveTo(5, -66); k.lineTo(9, -47); k.lineTo(4, -42); k.lineTo(0, -47); k.fill();
  k.save(); k.translate(2, -86); k.rotate(hawa ? .06 : Math.sin(G.t * 38) * .015); sir(k, L, mood, img); k.restore(); k.restore();
  rekha(k, [[-8, -58], [4, -48], [15, -55]], 8, shade(L.shirt, -.18)); gol(k, 16, -56, 5, L.skin); k.restore();
}
function chappal(k) { k.fillStyle = "#2f6fb8"; k.beginPath(); k.ellipse(3, -9, 20, 8, -.6, 0, TAU); k.fill(); rekha(k, [[0, -14], [11, -13], [7, -5]], 3, "#fff"); }
function kutta(k, ph) {
  const b = "#c98a4b", s = Math.sin(ph) * .9; k.save(); k.translate(0, -Math.abs(Math.cos(ph)) * 6);
  for (const [x, a] of [[-22, s], [-15, -s], [15, -s], [22, s]]) ang(k, x, -26, a, a - .3, 12, 7, b, "#8a5a2b", 4);
  rekha(k, [[-28, -36], [-42, -50 + Math.sin(ph * 2) * 6]], 7, b); dabba(k, -32, -46, 64, 25, 12, khada(k, b, -46, -21));
  k.save(); k.translate(36, -52); gol(k, 0, 0, 17, b); dabba(k, 4, -4, 24, 14, 6, "#e7bd8c"); gol(k, 27, -2, 4, TARE); dabba(k, 8, 8, 15, 6, 2, "#7a1d14"); for (const x of [10, 15, 20]) dabba(k, x, 8, 3, 4, 0, "#fff");
  k.fillStyle = "#8a5a2b"; k.beginPath(); k.ellipse(-9, -10, 6, 13, .6, 0, TAU); k.fill(); gol(k, 5, -6, 4.4, "#fff"); gol(k, 6.5, -6, 2.2, TARE); rekha(k, [[0, -13], [9, -10]], 2.6, TARE); k.restore(); k.restore();
}
function pahiya(k, x, r) { gol(k, x, -r, r, "#1b1f1d"); gol(k, x, -r, r * .5, "#cfd3cf"); const a = -G.scroll / r; rekha(k, [[x - Math.cos(a) * r * .5, -r - Math.sin(a) * r * .5], [x + Math.cos(a) * r * .5, -r + Math.sin(a) * r * .5]], 2, "#57635d"); }
function banaCheez(k, o) { // origin: beech mein, zameen par. Sab baayein dekh rahe hain
  const r = o.rang && khada(k, o.rang, -66, -10);
  if (o.kism === "cone") { dabba(k, -20, -7, 40, 7, 2, "#c7571a"); k.fillStyle = aada(k, "#f0772b", -14, 14); k.beginPath(); k.moveTo(-14, -7); k.lineTo(-4, -46); k.lineTo(4, -46); k.lineTo(14, -7); k.fill(); k.fillStyle = "#fff"; k.beginPath(); k.moveTo(-10.5, -21); k.lineTo(-8, -31); k.lineTo(8, -31); k.lineTo(10.5, -21); k.fill(); }
  if (o.kism === "gaddha") { k.fillStyle = "#6a716d"; k.beginPath(); k.ellipse(0, 12, o.w / 2 + 6, 15, 0, 0, TAU); k.fill(); k.fillStyle = "#151918"; k.beginPath(); k.ellipse(0, 12, o.w / 2, 11, 0, 0, TAU); k.fill(); k.fillStyle = "#4f8db0"; k.beginPath(); k.ellipse(6, 16, o.w / 3.4, 5, 0, 0, TAU); k.fill(); }
  if (o.kism === "scooter") { pahiya(k, -26, 11); pahiya(k, 26, 11); rekha(k, [[-26, -14], [-19, -44]], 5, "#2a2f2d"); rekha(k, [[-25, -46], [-13, -44]], 4, "#2a2f2d"); dabba(k, -24, -20, 52, 9, 4, r); dabba(k, 2, -34, 33, 18, 7, r); dabba(k, 0, -39, 32, 7, 3, "#1d1d1d");
    k.save(); k.translate(10, -1); rekha(k, [[4, -40], [-10, -30], [-12, -18]], 8, "#33245c"); dabba(k, -6, -65, 20, 28, 8, "#ffc83d"); rekha(k, [[2, -58], [-20, -46]], 6, "#ffc83d"); gol(k, 3, -75, 13, "#e8467c"); dabba(k, -11, -78, 12, 8, 3, "#cfe9f5"); k.restore(); }
  if (o.kism === "auto") { pahiya(k, -34, 11); pahiya(k, 32, 11); k.fillStyle = khada(k, "#1f8a4c", -46, -12); k.beginPath(); k.moveTo(-50, -14); k.lineTo(-44, -44); k.lineTo(48, -44); k.lineTo(48, -14); k.fill(); k.fillStyle = khada(k, "#ffc83d", -88, -40); k.beginPath(); k.moveTo(-42, -44); k.lineTo(-30, -80); k.quadraticCurveTo(10, -90, 46, -78); k.lineTo(48, -44); k.fill();
    k.fillStyle = "#cfe9f5"; k.beginPath(); k.moveTo(-36, -46); k.lineTo(-27, -72); k.lineTo(-6, -74); k.lineTo(-6, -46); k.fill(); gol(k, -14, -56, 8, "#c98a5b"); dabba(k, 2, -72, 36, 27, 3, "#2a2f2d"); gol(k, -47, -28, 5, "#fff6c9"); lekh(k, "MOOD NAHI", 4, -28, 11, "#fff"); }
  if (o.kism === "car") { dabba(k, -70, -40, 140, 28, 10, r); k.fillStyle = r; k.beginPath(); k.moveTo(-42, -38); k.lineTo(-22, -64); k.lineTo(32, -64); k.lineTo(52, -38); k.fill(); k.fillStyle = "#cfe9f5"; k.beginPath(); k.moveTo(-34, -40); k.lineTo(-18, -59); k.lineTo(2, -59); k.lineTo(2, -40); k.fill(); k.beginPath(); k.moveTo(8, -40); k.lineTo(8, -59); k.lineTo(29, -59); k.lineTo(42, -40); k.fill(); gol(k, -14, -47, 7, "#c98a5b"); gol(k, -66, -30, 5, "#fff6c9"); lekh(k, "PAPA KI HAI", 4, -32, 11, "#fff"); pahiya(k, -42, 13); pahiya(k, 42, 13); }
  if (o.kism === "truck") { dabba(k, -30, -102, 120, 84, 4, khada(k, "#17695d", -102, -18)); dabba(k, -30, -102, 120, 10, 3, "#ffc83d"); dabba(k, -30, -28, 120, 10, 0, "#b92d1c"); dabba(k, -90, -84, 58, 66, 8, khada(k, "#d2301c", -84, -18)); dabba(k, -90, -90, 58, 10, 4, "#ffc83d"); dabba(k, -86, -74, 32, 24, 4, "#cfe9f5"); gol(k, -66, -60, 8, "#c98a5b"); gol(k, -86, -32, 6, "#fff6c9"); lekh(k, "HORN OK", 30, -68, 17, "#ffc83d"); lekh(k, "phir bhi mat bajana", 30, -48, 11.5, "#fff"); pahiya(k, -60, 15); pahiya(k, 24, 15); pahiya(k, 62, 15); }
  if (o.kism === "bhains") { const s = Math.sin(G.t * 4) * .15; for (const x of [-32, -20, 24, 38]) rekha(k, [[x, -26], [x, -3]], 9, "#262b2b"); gola(k, 6, -42, 47, 24, "#434c4c"); rekha(k, [[50, -48], [56, -22 + s * 20]], 4, "#262b2b"); k.save(); k.translate(-44, -52); k.rotate(s * .5); gola(k, -4, 4, 17, 14, "#434c4c"); k.fillStyle = "#565f5f"; k.beginPath(); k.ellipse(-13, 11, 9, 8, 0, 0, TAU); k.fill(); k.strokeStyle = "#d8ccb2"; k.lineWidth = 5; k.beginPath(); k.arc(8, -12, 12, 2.6, 5.2); k.stroke(); gol(k, -7, -1, 4, "#fff"); gol(k, -8, 0, 2, TARE); k.restore(); }
  if (o.kism === "jahaz") { k.fillStyle = r; k.beginPath(); k.moveTo(34, -24); k.lineTo(56, -46); k.lineTo(62, -46); k.lineTo(56, -18); k.fill(); dabba(k, -56, -34, 114, 26, 13, khada(k, "#f4f6f2", -34, -8)); k.fillStyle = r; k.fillRect(-46, -15, 94, 4);
    k.fillStyle = "#7fb6cf"; k.beginPath(); k.moveTo(-52, -25); k.quadraticCurveTo(-46, -34, -34, -34); k.lineTo(-34, -24); k.fill(); lekh(k, "LATE HAI", 8, -23, 13, "#0a352f"); k.fillStyle = shade(o.rang || "#666666", -.25); k.beginPath(); k.moveTo(-14, -14); k.lineTo(14, -14); k.lineTo(34, 2); k.lineTo(18, 2); k.fill(); gola(k, 2, -4, 11, 6, "#8f9793"); }
  if (o.kism === "chappal") { k.save(); k.translate(0, -10); k.rotate(-G.t * 14); k.translate(-3, 9); chappal(k); k.restore(); }
}
function lekh(k, t, x, y, px, col, font = "Baloo 2", w = 700) { k.font = `${w} ${px}px "${font}", system-ui, sans-serif`; k.fillStyle = col; k.textAlign = "center"; k.textBaseline = "middle"; k.fillText(t, x, y); }
function rocket(k, s) { // origin: beech mein, naak upar
  k.save(); k.scale(s, s); k.fillStyle = "#2f6fb8"; k.beginPath(); k.moveTo(-6, 4); k.lineTo(-14, 17); k.lineTo(14, 17); k.lineTo(6, 4); k.fill();
  k.fillStyle = "#d2301c"; k.beginPath(); k.moveTo(0, -23); k.quadraticCurveTo(11, -8, 8, 15); k.lineTo(-8, 15); k.quadraticCurveTo(-11, -8, 0, -23); k.fill(); gol(k, 0, -4, 4.5, "#cfe9f5");
  const l = 17 + Math.sin(G.t * 40) * 5; k.fillStyle = "#f0772b"; k.beginPath(); k.moveTo(-7, 15); k.quadraticCurveTo(0, 20 + l * 1.5, 7, 15); k.fill(); k.fillStyle = "#ffc83d"; k.beginPath(); k.moveTo(-4, 15); k.quadraticCurveTo(0, 16 + l, 4, 15); k.fill(); k.restore();
}
function inaam(k, p) {
  gol(k, 0, 0, 25, "#fffaf0"); k.strokeStyle = "#b92d1c"; k.lineWidth = 3; k.beginPath(); k.arc(0, 0, 25, 0, TAU); k.stroke();
  if (p === "chai") { k.fillStyle = "#b8d7df"; k.beginPath(); k.moveTo(-10, -9); k.lineTo(10, -9); k.lineTo(7, 14); k.lineTo(-7, 14); k.fill(); k.fillStyle = "#b8702f"; k.beginPath(); k.moveTo(-9, -4); k.lineTo(9, -4); k.lineTo(6, 13); k.lineTo(-6, 13); k.fill(); rekha(k, [[-3, -13], [-1, -17]], 2, "#57635d"); rekha(k, [[4, -13], [6, -17]], 2, "#57635d"); }
  if (p === "rocket") { k.save(); k.rotate(.7); rocket(k, .8); k.restore(); }
  if (p === "samosa") { k.fillStyle = "#d9973c"; k.beginPath(); k.moveTo(0, -15); k.quadraticCurveTo(17, 2, 15, 12); k.quadraticCurveTo(0, 17, -15, 12); k.quadraticCurveTo(-17, 2, 0, -15); k.fill(); rekha(k, [[-9, 8], [0, 5], [9, 8]], 2, "#a86a1c"); }
  if (p === "chumbak") { k.strokeStyle = "#d2301c"; k.lineWidth = 8; k.lineCap = "butt"; k.beginPath(); k.arc(0, 1, 9, 0, Math.PI); k.stroke(); k.fillStyle = "#d2301c"; k.fillRect(-13, -7, 8, 9); k.fillRect(5, -7, 8, 9); k.fillStyle = "#8f9793"; k.fillRect(-13, -13, 8, 7); k.fillRect(5, -13, 8, 7); }
}

/* Din, shaam, raat: har 600 m par agla */
const WAQT = [["#8fd3ee", "#e9f3dd", "#9cc3b6", 0], ["#f08a4b", "#ffd98a", "#b5745a", 0], ["#101b3d", "#3b3f74", "#1c2650", 1]];
const hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)), mil = (a, b, t) => { const p = hex(a), q = hex(b); return `rgb(${p.map((v, i) => Math.round(v + (q[i] - v) * t))})`; };
const GEHRA = { truck:.85, car:.89, auto:.9, jahaz:.95 }; // kitni moti cheez hai
const AAGE = { truck:"#17695d", auto:"#d9a020", bhains:"#434c4c" };
function saancha(o) { // gaadi ka gehra chhapa: ise peeche se aage tak rakhte jao to thos lagti hai
  const key = o.kism + (o.rang || ""); if (saanche[key]) return saanche[key];
  const W = 250, H = 130, z = Math.min(2, S * dpr), k = kagaz(W * z, H * z), x = k.getContext("2d"), col = AAGE[o.kism] || o.rang || "#666666"; x.scale(z, z); x.translate(W / 2, H - 6); banaCheez(x, { kism:o.kism, rang:o.rang });
  x.globalCompositeOperation = "source-atop"; const g = x.createLinearGradient(0, -CHEEZ[o.kism].h - 8, 0, 0); g.addColorStop(0, shade(col, .12)); g.addColorStop(.16, shade(col, -.28)); g.addColorStop(.7, shade(col, -.55)); g.addColorStop(1, "#101312"); x.fillStyle = g; x.fillRect(-W / 2, -H, W, H + 10); return saanche[key] = k;
}
function motai(o) {
  const sb = GEHRA[o.kism]; if (!sb || o.ghoom || o.daba) return;
  const k = saancha(o), n = Math.min(gun < .8 ? 7 : gun < 1 ? 14 : 30, Math.ceil((1 - sb) * Math.max(215, Math.abs(o.x - VX)) / 1.8)); for (let i = 0; i < n; i++) { const s = sb + (1 - sb) * i / n; c.drawImage(k, VX + (o.x - VX) * s - 125 * s, HY + (-o.y0 - HY) * s - 124 * s, 250 * s, 130 * s); }
}
const px = (x, s) => VX + (x - VX) * s, py = (h, s) => HY + (-h - HY) * s; // x aur unchai ko gehraai s par parde par laao
const pat = (col, ...p) => { c.fillStyle = col; c.beginPath(); c.moveTo(p[0], p[1]); for (let i = 2; i < p.length; i += 2) c.lineTo(p[i], p[i + 1]); c.closePath(); c.fill(); };
const zs = y => (y - HY) / -HY; // zameen par y kitni gehraai par hai
function dukaan(j, raat) {
  const W = 262, s0 = .86, s1 = .6, a = j * 300 - G.scroll, b = a + W, u = 170 + ((j * 37) % 5 + 5) % 5 * 9, n = ((j * 5) % 12 + 12) % 12, col = ["#d9735b", "#5f9ea0", "#d9a441", "#8b7bb5", "#7ba05b"][((j * 3) % 5 + 5) % 5];
  const l = px(a, s0), q = px(b, s0), up = py(u, s0), nb = py(0, s0), ub = py(u, s1), bb = py(0, s1);
  pat(shade(col, .3), l, up, q, up, px(b, s1), ub, px(a, s1), ub); // chhat
  if (l > VX) pat(shade(col, -.42), l, up, l, nb, px(a, s1), bb, px(a, s1), ub); else if (q < VX) pat(shade(col, -.42), q, up, q, nb, px(b, s1), bb, px(b, s1), ub);
  c.save(); c.translate(l, nb); c.scale(s0, s0); const g = c.createLinearGradient(0, -u, 0, 0); g.addColorStop(0, shade(col, .1)); g.addColorStop(1, shade(col, -.22)); c.fillStyle = g; c.fillRect(0, -u, W, u); c.fillStyle = shade(col, .42); c.fillRect(-3, -u - 3, W + 6, 7);
  c.fillStyle = "#0003"; c.fillRect(12, -u + 16, W - 20, 62); dabba(c, 10, -u + 11, W - 20, 62, 5, "#fffaf0"); lekh(c, DUKAN[n][0], W / 2, -u + 31, 21, "#b92d1c", "Bungee", 400); lekh(c, DUKAN[n][1], W / 2, -u + 57, 19, "#1d2b27");
  c.fillStyle = "#1d2b2766"; c.fillRect(18, -80, 106, 80); c.fillStyle = raat > .5 ? "#ffd98a" : "#33433f"; c.fillRect(22, -76, 98, 70); if (raat <= .5) pat("#ffffff1f", 40, -76, 66, -76, 46, -6, 22, -6);
  c.fillStyle = "#3b2414"; c.fillRect(154, -86, 74, 86); c.fillStyle = "#6b472c"; c.fillRect(159, -81, 64, 81); gol(c, 213, -40, 3.5, "#ffc83d");
  c.fillStyle = "#0003"; c.fillRect(16, -76, 110, 9); for (let i = 0; i < 6; i++) pat(i % 2 ? "#fff" : "#c4301e", 20 + i * 17, -96, 37 + i * 17, -96, 36 + i * 18.6, -74, 17.4 + i * 18.6, -74); // chhajja aage nikla hua
  c.restore();
}
let baadalYaad, jhaadiYaad;
function baadal() { if (baadalYaad) return baadalYaad; const k = kagaz(96, 96), x = k.getContext("2d"), g = x.createLinearGradient(0, 0, 0, 96); g.addColorStop(.2, "#ffffff"); g.addColorStop(1, "#d3e4ec"); x.fillStyle = g; x.beginPath(); x.arc(48, 48, 47, 0, TAU); x.fill(); return baadalYaad = k; }
function jhaadi() { // patton wali jhaadi ka ek tukda, dono sire jud jaate hain
  if (jhaadiYaad) return jhaadiYaad; const k = kagaz(600, 300), x = k.getContext("2d"); let n = 7; const b = () => (n = n * 16807 % 2147483647) / 2147483647;
  for (let i = 0; i < 1500; i++) { const f = i / 1500, X = b() * 600, upar = 62 + Math.sin(X / 600 * TAU * 3) * 14 + Math.sin(X / 600 * TAU * 7 + 1) * 9, Y = upar + f * 215 + b() * 26 - 10, a = b() * 3, R = 9 + b() * 9 + f * 5; x.fillStyle = shade(["#1f7d69", "#186b59", "#2a8f73", "#125548"][Math.floor(b() * 4)], -f * .45 - (Y > upar + 60 ? .08 : 0));
    for (const d of [-600, 0, 600]) if (X + d > -30 && X + d < 630) { x.beginPath(); x.ellipse(X + d, Y, R, R * .45, a, 0, TAU); x.fill(); } }
  x.fillStyle = "#0c3f36"; x.fillRect(0, 282, 600, 18); return jhaadiYaad = k;
}
/* Din, shaam, raat ke hisaab se poora scene. Dooriyan: shehar, dukaan .86, footpath, road 1, jhaadi 1.6 */
function bhoomi() { // poora scene; iske baad c.translate(0, ZY) laga rehta hai, draw() do baar restore kare
  c.setTransform(dpr * S, 0, 0, dpr * S, 0, 0);
  if (G.hila > 0) c.translate(rnd(-9, 9) * G.hila * 2, rnd(-7, 7) * G.hila * 2);
  const khel = G.haal !== "menu"; c.save(); if (khel && G.zoom > 1.001) { c.translate(PX, ZY - 60); c.scale(G.zoom, G.zoom); c.translate(-PX, 60 - ZY); }
  HY = -215 - (khel ? G.y * .07 : 0); // koodne par camera zara sa uthta hai
  const m = khel ? G.scroll / 30 / 600 : 0, i = Math.floor(m) % 3, f = clamp((m % 1 - .8) / .2, 0, 1), A = WAQT[i], B = WAQT[(i + 1) % 3], raat = A[3] + (B[3] - A[3]) * f, L = -30, R = VW + 30;
  const g = c.createLinearGradient(0, 0, 0, ZY + HY); g.addColorStop(0, mil(A[0], B[0], f)); g.addColorStop(1, mil(A[1], B[1], f)); c.fillStyle = g; c.fillRect(L, -30, VW + 60, ZY + 40);
  if (raat > .1) { c.globalAlpha = raat; for (let j = 0; j < 26; j++) gol(c, (j * 137.5) % VW, (j * 71) % (ZY * .5), j % 3 ? 1.3 : 2.1, "#fff"); c.globalAlpha = 1; }
  const sx = VW * .78, sy = ZY * .27; c.globalAlpha = .55; c.drawImage(dhundhla(raat > .5 ? "#aab4e8" : "#fff3c4"), sx - 105, sy - 105, 210, 210); c.globalAlpha = 1;
  if (raat > .5) { c.fillStyle = "#f3ecdc"; c.beginPath(); c.arc(sx, sy, 32, .5, 4.3); c.quadraticCurveTo(sx - 16, sy + 12, sx + 28, sy + 15); c.fill(); } else { c.fillStyle = "#fff6d2"; c.beginPath(); c.arc(sx, sy, 34, 0, TAU); c.fill(); }
  if (gun > .8) { c.globalAlpha = .9 - raat * .7; const bw = VW + 260; for (let j = 0; j < 4; j++) { const x = (((j * bw / 4 + 60 - G.scroll * .03 - G.t * 4) % bw) + bw) % bw - 130, y = ZY * (.12 + (j * 37 % 4) * .075); for (const [a, b, w, h] of [[-34, 6, 26, 17], [34, 7, 25, 16], [0, 0, 36, 27]]) c.drawImage(baadal(), x + a - w, y + b - h, w * 2, h * 2); } c.globalAlpha = 1; }

  c.save(); c.translate(0, ZY);
  // door ka shehar
  const sc = mil(A[2], B[2], f), sd = G.scroll * .1, sw = 74; for (let j = Math.floor(sd / sw) - 1; j * sw - sd < R; j++) { const h = 34 + ((j * 7919) % 97 + 97) % 97 * .85, x = j * sw - sd, w = 56, y = HY - h; c.fillStyle = sc; c.fillRect(x, y, w, h + 30); c.fillStyle = "#00000026"; if (x > VX) pat("#00000026", x, y, x - 11, y + 7, x - 11, HY + 30, x, HY + 30); else if (x + w < VX) pat("#00000026", x + w, y, x + w + 11, y + 7, x + w + 11, HY + 30, x + w, HY + 30);
    if (gun > .9) { c.fillStyle = raat > .5 ? "#ffd98a99" : "#ffffff30"; for (let a = 0; a < 3; a++) for (let b = 10; b < h - 8; b += 17) if ((a * 5 + b + j) % 3) c.fillRect(x + 9 + a * 15, y + b, 7, 8); } }
  let q = c.createLinearGradient(0, HY, 0, 0); q.addColorStop(0, raat > .5 ? "#2c3350" : "#a8b38d"); q.addColorStop(1, raat > .5 ? "#4d4a4a" : "#a09a86"); c.fillStyle = q; c.fillRect(L, HY, VW + 60, -HY);
  // dukaanein: kinare wali pehle, beech wali baad mein
  const j0 = Math.floor((G.scroll + VX + (L - VX) / .6) / 300) - 1, j1 = Math.ceil((G.scroll + VX + (R - VX) / .6) / 300), bm = (G.scroll + VX - 131) / 300, saari = []; for (let j = j0; j <= j1; j++) saari.push(j); saari.sort((a, b) => Math.abs(b - bm) - Math.abs(a - bm)); for (const j of saari) dukaan(j, raat);
  if (raat > .05) { c.fillStyle = `rgba(10,16,45,${raat * .4})`; c.fillRect(L, HY - 6, VW + 60, -HY + 6); }
  // footpath
  c.fillStyle = raat > .5 ? "#7d7869" : "#c9bfa6"; c.fillRect(L, -30, VW + 60, 19); c.fillStyle = raat > .5 ? "#55524a" : "#8d8674"; c.fillRect(L, -11, VW + 60, 7);
  c.strokeStyle = "#00000024"; c.lineWidth = 1.5; c.beginPath(); const sF = zs(-30), sN = zs(-11); for (let x = -(G.scroll % 64) - 128; x < VW + 200; x += 64) { c.moveTo(px(x, sF), -30); c.lineTo(px(x, sN), -11); } c.stroke();
  // road
  q = c.createLinearGradient(0, -4, 0, Math.min(150, VH - ZY)); q.addColorStop(0, raat > .5 ? "#232827" : "#3d4442"); q.addColorStop(1, raat > .5 ? "#343a39" : "#59615e"); c.fillStyle = q; c.fillRect(L, -4, VW + 60, VH - ZY + 40); c.fillStyle = "#0003"; c.fillRect(L, -4, VW + 60, 5);
  const patti = (y, h, lamba, har, col) => { const a = zs(y), b = zs(y + h); for (let x = -(G.scroll % har) - har; px(x, a) < R + 40; x += har) pat(col, px(x, a), y, px(x + lamba, a), y, px(x + lamba, b), y + h, px(x, b), y + h); };
  const niche = VH - ZY; patti(26, 5, 34, 330, "#0000001f"); patti(Math.min(56, niche * .46), 9, 62, 124, "#f3ecdc"); if (niche > 100) patti(Math.min(100, niche * .8), 6, 48, 410, "#0000001f");
  // khambe
  for (let x = -(G.scroll % 460) - 460; x < VW + 460; x += 460) { const s = zs(-19), a = px(x, s), u = py(205, s), l = a > VX ? -1 : 1; if (a < -60 || a > VW + 60) continue; saaya(a, 16, .4, -18); c.fillStyle = "#3b4644"; c.fillRect(a - 3.5, u, 7, -19 - u); c.fillStyle = "#7f8b88"; c.fillRect(a, u, 2, -19 - u); rekha(c, [[a, u + 2], [a + 30 * l, u - 7]], 5, "#3b4644"); dabba(c, a + 30 * l - 11, u - 9, 22, 7, 3, "#ffe9a8");
    if (raat > .2) { c.globalAlpha = raat * .6; c.drawImage(dhundhla("#ffd98a"), a + 30 * l - 60, u - 60, 120, 120); c.globalAlpha = 1; } }
  if (niche > 160) { c.fillStyle = "#0c3f36"; c.fillRect(L, 200, VW + 60, niche); const k = jhaadi(), W = 300; for (let x = -((G.scroll * 1.65) % W) - W; x < VW + W; x += W) c.drawImage(k, x, 104, W + .6, 150); }
  return khel;
}
function at(x, y, fn) { c.save(); c.translate(x, y); fn(); c.restore(); }
function bulbula(t) { // character ke sir ke upar
  c.save(); c.font = '700 26px "Baloo 2", system-ui, sans-serif'; const w = c.measureText(t).width + 36, x = clamp(PX + 30, w / 2 + 12, VW - w / 2 - 12), y = ZY - 60 - 72 * G.zoom - 40;
  c.fillStyle = "#fff"; c.beginPath(); c.moveTo(PX + 4, y + 18); c.lineTo(PX + 12, y + 42); c.lineTo(PX + 30, y + 18); c.fill(); dabba(c, x - w / 2, y - 24, w, 48, 16, "#fff"); lekh(c, t, x, y + 2, 26, "#b92d1c"); c.restore();
}
function parda(t, a) { // upar wali line, chhoti screen par do line mein
  const max = Math.min(VW - 50, 620), px = 25; c.font = `700 ${px}px "Baloo 2", system-ui, sans-serif`;
  const lines = [""]; for (const w of t.split(" ")) { const n = lines.length - 1; if (lines[n] && c.measureText(lines[n] + " " + w).width > max - 40) lines.push(w); else lines[n] += (lines[n] ? " " : "") + w; }
  const w = Math.max(...lines.map(l => c.measureText(l).width)) + 40, h = lines.length * 31 + 16, y = Math.max(62 / S + 84, ZY - 400 - h / 2), s = calm ? 1 : Math.min(1, .7 + a * 2.4);
  c.save(); c.translate(clamp(PX + w / 2 + 70, VW / 2, Math.max(VW / 2, VW - w / 2 - 14)), y); c.scale(s, s); dabba(c, -w / 2, -h / 2, w, h, 12, "#ffc83d"); lines.forEach((l, i) => lekh(c, l, 0, -h / 2 + 8 + 31 * (i + .5) + 1, px, "#0a352f")); c.restore();
}

/* ---------- Chalana ---------- */
let pichhla = 0, aam = 1 / 60, ginti = 0, dheere = 0, waqt = 0, theek = 0, koshish = 5, ghate = 0, pehleMs = 0, band = 0; const PURA = Math.min(2, devicePixelRatio || 1);
function frame(now) {
  requestAnimationFrame(frame); if (demoRuka) { pichhla = now; return; } if (DEMO) demoKhelo();
  const asli = (now - pichhla) / 1000 || 0; pichhla = now; let dt = Math.min(.05, asli);
  if (asli < .1) { aam += (asli - aam) * .08; if (Math.abs(asli - aam) < aam * .45) dt = aam; } // chhote jhatke barabar kar do
  if (now > 1800 && asli < .6) { waqt += asli; ginti++; if (asli > .0225) dheere++; // har aadhe second jaancho: 45 fps se kam ho to bareeki ghatao, par atakne mat do
    if (waqt > .6) { const ms = waqt / ginti; if (!band && ghate >= 2 && ms > pehleMs * .87) { band = 1; gun = PURA; naap(); } // bareeki ghatane se farak hi nahi pada (jaise iPhone ka Low Power Mode, 30 fps): poori saaf tasveer rakho
      else if (!band && dheere > ginti * .5 && gun > .55) { if (!ghate++) pehleMs = ms; gun = clamp(Math.min(gun, devicePixelRatio || 1) * clamp(Math.sqrt(.0165 / ms), .55, .88), .55, 2); theek = 0; naap(); }
      else if (!band && gun < PURA && dheere < 2 && ++theek > 5 && koshish > 0) { koshish--; theek = ghate = 0; gun = Math.min(PURA, gun * 1.25); naap(); } // jhatka guzar gaya: bareeki wapas lao
      waqt = ginti = dheere = 0; } }
  if (G.haal !== "ruka" && G.haal !== "khatam") for (; dt > 1e-6; dt -= .0125) step(Math.min(dt, .0125));
  draw();
  ankDikhao();
}
function chupDikhao() { $("chup").setAttribute("aria-pressed", chup); $("chup").setAttribute("aria-label", chup ? "Sound chalu karo" : "Sound band karo"); }
$("chup").onclick = e => { chup = !chup; yaad.set("chup", chup ? "1" : "0"); if (chup) bandKaro(); chupDikhao(); e.currentTarget.blur(); }; chupDikhao();
function faceLagao(url) { if (!url) { face = null; return menuBanao(); } const i = new Image(); i.onload = () => { face = i; menuBanao(); }; i.src = url; }
let face = null;
function asar() { // dhuaan, dhool aur udte hue number
  for (const p of G.dhool) { const m = p.a / (p.l || .6); c.globalAlpha = (1 - m) * (p.l ? .85 : 1); gol(c, p.x, -p.y, p.r * (p.l ? 1 + m * 3.4 : 1), p.col); } c.globalAlpha = 1;
  for (const p of G.likha) { c.globalAlpha = 1 - p.a; c.lineWidth = 5; c.strokeStyle = "#0a352f"; c.font = '400 26px "Bungee", sans-serif'; c.textAlign = "center"; c.textBaseline = "middle"; c.strokeText(p.t, p.x, -p.y); lekh(c, p.t, p.x, -p.y, 26, p.col, "Bungee", 400); } c.globalAlpha = 1;
}
function dil() { // kitni jaan bachi
  for (let j = 0; j < 3; j++) { const x = 30 + j * 30, y = 62 / S + 28; c.fillStyle = j < G.jaan ? "#d2301c" : "#0005"; c.beginPath(); c.moveTo(x, y + 11); c.bezierCurveTo(x - 20, y - 3, x - 9, y - 16, x, y - 6); c.bezierCurveTo(x + 9, y - 16, x + 20, y - 3, x, y + 11); c.fill(); if (j < G.jaan) { c.fillStyle = "#ffffff80"; c.beginPath(); c.arc(x - 5, y - 4, 2.4, 0, TAU); c.fill(); } }
}
