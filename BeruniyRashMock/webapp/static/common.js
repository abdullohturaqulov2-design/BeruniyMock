// Umumiy yordamchilar (user va admin Mini App uchun)
const tg = window.Telegram && window.Telegram.WebApp;
if (tg) { try { tg.ready(); tg.expand(); } catch (e) {} }
const QS = new URLSearchParams(location.search);
let TOKEN = QS.get('t') || sessionStorage.getItem('brm_t') || '';
if (QS.get('t')) sessionStorage.setItem('brm_t', TOKEN);

const $ = (s, r = document) => r.querySelector(s);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

function authHeaders(extra = {}) {
  const h = { ...extra };
  if (tg && tg.initData) h['X-Init-Data'] = tg.initData;
  if (TOKEN) h['X-Auth-Token'] = TOKEN;
  return h;
}
async function api(path, opt = {}) {
  const o = { method: opt.method || 'GET', headers: authHeaders() };
  if (opt.json !== undefined) { o.headers['Content-Type'] = 'application/json'; o.body = JSON.stringify(opt.json); }
  if (opt.form) o.body = opt.form;
  const r = await fetch(path, o);
  if (!r.ok) {
    let d = ''; try { d = (await r.json()).detail; } catch (e) {}
    const err = new Error(d || r.statusText); err.status = r.status; err.detail = d; throw err;
  }
  return r.json();
}
async function blobUrl(path) {
  const r = await fetch(path, { headers: authHeaders() });
  if (!r.ok) throw new Error('blob');
  return URL.createObjectURL(await r.blob());
}
async function downloadBlob(path, filename) {
  const url = await blobUrl(path);
  const a = document.createElement('a'); a.href = url; a.download = filename; document.body.appendChild(a); a.click(); a.remove();
}

// mavzu: kunduzgi / tungi
function applyTheme(m) {
  document.documentElement.setAttribute('data-theme', m);
  localStorage.setItem('brm_theme', m);
  try { tg && tg.setHeaderColor(m === 'dark' ? '#0b1020' : '#f3f5fb'); tg && tg.setBackgroundColor(m === 'dark' ? '#0b1020' : '#f3f5fb'); } catch (e) {}
}
function initTheme() { applyTheme(localStorage.getItem('brm_theme') || (tg && tg.colorScheme) || 'light'); }
function toggleTheme() { applyTheme(document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark'); }
initTheme();

function toast(msg, ms = 2400) {
  const d = document.createElement('div'); d.className = 'toast'; d.textContent = msg; document.body.appendChild(d);
  setTimeout(() => d.remove(), ms);
}
function openSheet(html) {
  closeSheet();
  const bg = document.createElement('div'); bg.className = 'sheet-bg'; bg.id = 'sheet';
  bg.innerHTML = `<div class="sheet">${html}</div>`;
  bg.addEventListener('click', e => { if (e.target === bg) closeSheet(); });
  document.body.appendChild(bg);
  return bg.firstChild;
}
function closeSheet() { const s = $('#sheet'); if (s) s.remove(); }
function confirmBox(msg) {
  return new Promise(res => {
    if (tg && tg.showConfirm) tg.showConfirm(msg, ok => res(!!ok)); else res(confirm(msg));
  });
}
const pad = n => String(n).padStart(2, '0');
function fmtDate(iso) { if (!iso) return '—'; const d = new Date(iso); return `${pad(d.getDate())}.${pad(d.getMonth() + 1)}.${d.getFullYear()} ${pad(d.getHours())}:${pad(d.getMinutes())}`; }
function fmtDur(sec) {
  sec = Math.max(0, Math.floor(sec || 0)); const h = Math.floor(sec / 3600), m = Math.floor(sec % 3600 / 60), s = sec % 60;
  return h ? `${h}:${pad(m)}:${pad(s)}` : `${m}:${pad(s)}`;
}
function fmtClock(sec) { sec = Math.max(0, Math.floor(sec)); const h = Math.floor(sec / 3600), m = Math.floor(sec % 3600 / 60), s = sec % 60; return `${pad(h)}:${pad(m)}:${pad(s)}`; }
const levelBadge = l => l ? `<span class="badge L-${esc(l)}">${esc(l)}</span>` : '';
const spinner = () => '<div class="spin"></div>';
const fullName = u => ((u.first_name || '') + ' ' + (u.last_name || '')).trim() || (u.username ? '@' + u.username : String(u.chat_id));
//const avatar = (u, cls = '') => u.selfie ? `<img class="avatar ${cls}" src="${esc(u.selfie)}">` : `<div class="avatar ${cls}">👤</div>`;
const DEFAULT_AVATAR = 'webapp/static/default-avatar.png';
const avatar = (u, cls = '') => {
  const src = (u && u.selfie) ? u.selfie : DEFAULT_AVATAR;
  return `<img class="avatar ${cls}" src="${esc(src)}" alt="avatar" onerror="this.onerror=null;this.src='${DEFAULT_AVATAR}';">`;
};
//```[cite: 15]

//### Nima o‘zgaradi?
//* `u.selfie` bo‘sh bo‘lsa ham, `DEFAULT_AVATAR` (`/static/default-avatar.png`) chiqadi[cite: 15].
//* `u.selfie` bor bo‘lsa-yu, lekin yuklanmay qolsa (`onerror`), buzilgan rasm o‘rniga yana `/static/default-avatar.png` ko‘rinadi[cite: 15].
//* `index.html` ga hech narsa qo‘shish shart emas, u allaqachon `/static/common.js` ni ulab olgan[cite: 18].

//Esda tuting: `webapp/static/default-avatar.png` fayli haqiqatan joyida turgan bo‘lsin, aks holda `onerror` ham 404 ga tushadi[cite: 15].


function newsHtml(n) {
  let media = '';
  if (n.media_type === 'image') media = `<img src="${esc(n.media_url)}" loading="lazy">`;
  if (n.media_type === 'video') media = `<video src="${esc(n.media_url)}" controls playsinline preload="metadata"></video>`;
  return `<div class="card news"><div class="muted">${fmtDate(n.created_at)}</div>${n.title ? `<h3>${esc(n.title)}</h3>` : ''}${media}${n.text ? `<p>${esc(n.text)}</p>` : ''}</div>`;
}
