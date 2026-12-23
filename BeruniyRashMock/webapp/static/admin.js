/* BeruniyRashMock - admin Mini App */
const I = {
uz: { nav_dash:'Dashboard', nav_tests:'Testlar', nav_users:'Foydalanuvchilar', nav_set:'Sozlamalar', nav_res:'Natijalar',
  users:'Foydalanuvchilar', tests:'Testlar', active:'Faol', attempts:'Urinishlar', certs:'Sertifikatlar', reg7:"So'nggi 7 kun ro'yxatdan o'tganlar", active_tests:'Faol testlar',
  news_new:"📰 Yangilik qo'shish", title:'Sarlavha', text:'Matn', media:'Rasm yoki video (ixtiyoriy)', notify:'Foydalanuvchilarga bot orqali ham yuborish', publish:'Nashr qilish', news:'Yangiliklar', del:"O'chirish", no_news:"Yangiliklar yo'q",
  new_test:'Yangi test boshlash', end_test:'Mavjud testni tugatish', answer_key:'Javoblar titul', marked:'Belgilangan', code:'Test kodi', code_ph:'Faqat raqam (3-10)', test_title:'Test nomi (ixtiyoriy)', pdf_opt:'Test PDF (ixtiyoriy)', start_test:'🚀 Testni boshlash',
  open_hint:"Yopiq savollar: a) va b) javobini yozing. Bir nechta to'g'ri variant uchun | belgisidan foydalaning (masalan: 12|12.0)", fill_all:'Barcha 45 ta javobni belgilang', code_digits:'Test kodi faqat raqamlardan iborat bo‘lsin (3–10)', code_exists:'Bunday kodli test mavjud',
  started_ok:'✅ Test boshlandi va foydalanuvchilarga xabar yuborilmoqda', active_for:'Faol', left:'Qoldi', participants:'Ishtirokchilar', finish:'Yakunlash', confirm_finish:'Testni yakunlaysizmi? Natijalar hisoblanadi.', finished_ok:'✅ Test yakunlandi, natijalar hisoblanmoqda',
  upload_pdf:'📄 PDF yuklash', pdf_sent:'✅ PDF yuklandi va foydalanuvchilarga yuborilmoqda', no_tests:"Testlar yo'q", status_active:'Faol', status_fin:'Yakunlangan', h:'soat', m:'daq',
  search:'Qidirish...', all:'Barchasi', total:'Jami', overall:"Umumiy o'rin", avg:"O'rtacha", best:'Eng yaxshi', place:"o'rin", of:'dan', took:'qatnashdi', no_users:"Foydalanuvchi yo'q", no_rows:"Natijalar yo'q",
  phone:'Telefon', age:'Yosh', loc:'Manzil', username:'Username', chat_id:'Chat ID', reg_at:"Ro'yxatdan o'tgan", attempts_list:'Ishlagan testlari', pending:'Natija kutilmoqda', close:'Yopish',
  admins:'Adminlar', add_admin:"Admin qo'shish (chat ID)", add:"Qo'shish", remove:'Olib tashlash', lang_default:"Yangi foydalanuvchilar uchun standart til", lang_admin:'Admin panel tili', duration:'Test davomiyligi (daqiqa)', save:'Saqlash', saved:'✅ Saqlandi',
  cert_tpl:'Sertifikat shabloni', cert_hint:'Shablon rasmini (PNG/JPG, tavsiya: 1754×1240) yuklang. Rasm, ism, daraja, foiz, sana va QR kod shu shablon ustiga chiziladi.', upload:'Shablon yuklash', reset:'Standartga qaytarish', preview:"Ko'rish (namuna)", theme:'Mavzu',
  report:'📄 PDF hisobot', time:'Vaqt', err:'Xatolik', finished_tests:'Yakunlangan testlar', avg_pct:"O'rtacha foiz", cert_count:'Sertifikat olganlar', no_access:'Bu bo‘lim faqat adminlar uchun.', correct:"To'g'ri" },
ru: { nav_dash:'Дашборд', nav_tests:'Тесты', nav_users:'Пользователи', nav_set:'Настройки', nav_res:'Результаты',
  users:'Пользователи', tests:'Тесты', active:'Активные', attempts:'Попытки', certs:'Сертификаты', reg7:'Регистрации за 7 дней', active_tests:'Активные тесты',
  news_new:'📰 Добавить новость', title:'Заголовок', text:'Текст', media:'Фото или видео (необязательно)', notify:'Также отправить пользователям в бот', publish:'Опубликовать', news:'Новости', del:'Удалить', no_news:'Новостей нет',
  new_test:'Начать новый тест', end_test:'Завершить тест', answer_key:'Бланк ответов', marked:'Отмечено', code:'Код теста', code_ph:'Только цифры (3-10)', test_title:'Название теста (необязательно)', pdf_opt:'PDF теста (необязательно)', start_test:'🚀 Начать тест',
  open_hint:'Открытые вопросы: укажите ответы a) и b). Для нескольких верных вариантов используйте | (например: 12|12.0)', fill_all:'Отметьте все 45 ответов', code_digits:'Код теста — только цифры (3–10)', code_exists:'Тест с таким кодом уже есть',
  started_ok:'✅ Тест начат, пользователям отправляются уведомления', active_for:'Активен', left:'Осталось', participants:'Участники', finish:'Завершить', confirm_finish:'Завершить тест? Результаты будут подсчитаны.', finished_ok:'✅ Тест завершён, результаты считаются',
  upload_pdf:'📄 Загрузить PDF', pdf_sent:'✅ PDF загружен и отправляется пользователям', no_tests:'Тестов нет', status_active:'Активен', status_fin:'Завершён', h:'ч', m:'мин',
  search:'Поиск...', all:'Все', total:'Всего', overall:'Общее место', avg:'Средний', best:'Лучший', place:'место', of:'из', took:'участвовало', no_users:'Пользователей нет', no_rows:'Результатов нет',
  phone:'Телефон', age:'Возраст', loc:'Адрес', username:'Username', chat_id:'Chat ID', reg_at:'Регистрация', attempts_list:'Решённые тесты', pending:'Ожидание результата', close:'Закрыть',
  admins:'Админы', add_admin:'Добавить админа (chat ID)', add:'Добавить', remove:'Убрать', lang_default:'Язык по умолчанию для новых пользователей', lang_admin:'Язык админ-панели', duration:'Длительность теста (мин)', save:'Сохранить', saved:'✅ Сохранено',
  cert_tpl:'Шаблон сертификата', cert_hint:'Загрузите изображение шаблона (PNG/JPG, рекомендуется 1754×1240). Фото, имя, уровень, процент, даты и QR-код рисуются поверх него.', upload:'Загрузить шаблон', reset:'Вернуть стандартный', preview:'Предпросмотр', theme:'Тема',
  report:'📄 PDF отчёт', time:'Время', err:'Ошибка', finished_tests:'Завершённые тесты', avg_pct:'Средний процент', cert_count:'Получили сертификат', no_access:'Раздел только для админов.', correct:'Верных' },
en: { nav_dash:'Dashboard', nav_tests:'Tests', nav_users:'Users', nav_set:'Settings', nav_res:'Results',
  users:'Users', tests:'Tests', active:'Active', attempts:'Attempts', certs:'Certificates', reg7:'Registrations, last 7 days', active_tests:'Active tests',
  news_new:'📰 Add news', title:'Title', text:'Text', media:'Image or video (optional)', notify:'Also send to users via the bot', publish:'Publish', news:'News', del:'Delete', no_news:'No news',
  new_test:'Start new test', end_test:'End active test', answer_key:'Answer sheet', marked:'Marked', code:'Test code', code_ph:'Digits only (3-10)', test_title:'Test title (optional)', pdf_opt:'Test PDF (optional)', start_test:'🚀 Start test',
  open_hint:'Open questions: enter answers a) and b). Use | for several accepted answers (e.g. 12|12.0)', fill_all:'Mark all 45 answers', code_digits:'Test code must be digits only (3–10)', code_exists:'A test with this code already exists',
  started_ok:'✅ Test started, notifying users', active_for:'Active for', left:'Left', participants:'Participants', finish:'Finish', confirm_finish:'Finish the test? Results will be calculated.', finished_ok:'✅ Test finished, calculating results',
  upload_pdf:'📄 Upload PDF', pdf_sent:'✅ PDF uploaded and being sent to users', no_tests:'No tests', status_active:'Active', status_fin:'Finished', h:'h', m:'min',
  search:'Search...', all:'All', total:'Total', overall:'Overall rank', avg:'Average', best:'Best', place:'place', of:'of', took:'took part', no_users:'No users', no_rows:'No results',
  phone:'Phone', age:'Age', loc:'Location', username:'Username', chat_id:'Chat ID', reg_at:'Registered', attempts_list:'Tests taken', pending:'Awaiting result', close:'Close',
  admins:'Admins', add_admin:'Add admin (chat ID)', add:'Add', remove:'Remove', lang_default:'Default language for new users', lang_admin:'Admin panel language', duration:'Test duration (min)', save:'Save', saved:'✅ Saved',
  cert_tpl:'Certificate template', cert_hint:'Upload the template image (PNG/JPG, recommended 1754×1240). Photo, name, level, percent, dates and QR code are drawn on top.', upload:'Upload template', reset:'Reset to default', preview:'Preview', theme:'Theme',
  report:'📄 PDF report', time:'Time', err:'Error', finished_tests:'Finished tests', avg_pct:'Average %', cert_count:'Certified', no_access:'Admins only.', correct:'Correct' }
};
let LANG = 'uz';
const t = k => (I[LANG] && I[LANG][k]) || I.uz[k] || k;
const app = $('#app');
const TABS = [['dash', '📊', 'nav_dash'], ['tests', '📝', 'nav_tests'], ['users', '👥', 'nav_users'], ['set', '⚙️', 'nav_set'], ['res', '🏆', 'nav_res']];
const A = { tab: 'dash', key: {}, sub: 'new', me: null };

function renderTabbar() {
  $('#tabbar').innerHTML = TABS.map(([id, ic, k]) => `<button data-tab="${id}" class="${A.tab === id ? 'on' : ''}"><i>${ic}</i>${esc(t(k))}</button>`).join('');
  document.querySelectorAll('#tabbar button').forEach(b => b.onclick = () => go(b.dataset.tab));
}
function header() {
  const dark = document.documentElement.getAttribute('data-theme') === 'dark';
  return `<div class="top"><div class="brand"><div class="logo">🛠</div>Admin · BeruniyRashMock</div><button class="icon-btn" id="themeBtn">${dark ? '☀️' : '🌙'}</button></div>`;
}
function bindHeader() { const b = $('#themeBtn'); if (b) b.onclick = () => { toggleTheme(); b.textContent = document.documentElement.getAttribute('data-theme') === 'dark' ? '☀️' : '🌙'; }; }
function dl(path, name) {
  if (tg && TOKEN && tg.openLink) tg.openLink(`${location.origin}${path}${path.includes('?') ? '&' : '?'}t=${encodeURIComponent(TOKEN)}`);
  else downloadBlob(path, name).catch(() => toast(t('err')));
}
const errMsg = e => ({ code_digits: t('code_digits'), code_exists: t('code_exists') }[e.detail] || (t('err') + ': ' + (e.detail || e.message)));
const fmtElapsed = s => { const h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60); return (h ? `${h} ${t('h')} ` : '') + `${m} ${t('m')}`; };

async function go(tab) {
  A.tab = tab; closeSheet(); renderTabbar(); window.scrollTo(0, 0);
  app.onclick = app.oninput = null;
  app.innerHTML = header() + spinner(); bindHeader();
  try {
    await ({ dash: vDash, tests: vTests, users: vUsers, set: vSet, res: vRes }[tab])();
  } catch (e) { app.innerHTML = header() + `<div class="empty"><i>⚠️</i>${esc(errMsg(e))}</div>`; bindHeader(); }
}

/* ---------------- Dashboard ---------------- */
async function vDash() {
  const d = await api('/api/admin/dashboard'), s = d.stats, mx = Math.max(1, ...d.chart.map(c => c.count));
  app.innerHTML = header() + `<div class="grid2" style="margin-bottom:12px">
    <div class="stat"><span>👥 ${esc(t('users'))}</span><b>${s.users}</b></div><div class="stat"><span>📝 ${esc(t('tests'))}</span><b>${s.tests}</b></div>
    <div class="stat"><span>🔥 ${esc(t('active'))}</span><b>${s.active}</b></div><div class="stat"><span>🧾 ${esc(t('attempts'))}</span><b>${s.attempts}</b></div></div>
  <div class="card"><h3>📈 ${esc(t('reg7'))}</h3><div class="bars">${d.chart.map(c => `<div><span>${c.count}</span><i style="height:${c.count / mx * 70}px"></i>${c.date}</div>`).join('')}</div></div>
  <div class="card"><h3>${esc(t('news_new'))}</h3>
    <label>${esc(t('title'))}</label><input id="nt"><label>${esc(t('text'))}</label><textarea id="nx" rows="4"></textarea>
    <label>${esc(t('media'))}</label><input type="file" id="nm" accept="image/*,video/*">
    <label style="display:flex;gap:8px;align-items:center;color:var(--text)"><input type="checkbox" id="nn" style="width:auto"> ${esc(t('notify'))}</label>
    <button class="btn" id="np" style="margin-top:10px">${esc(t('publish'))}</button></div>
  <h2>📰 ${esc(t('news'))}</h2>${d.news.length ? d.news.map(n => newsHtml(n).replace(/<\/div>$/, `<button class="btn danger sm" data-del="${n.id}">🗑 ${esc(t('del'))}</button></div>`)).join('') : `<div class="empty"><i>📰</i>${esc(t('no_news'))}</div>`}`;
  bindHeader();
  $('#np').onclick = async () => {
    const fd = new FormData(); fd.append('title', $('#nt').value); fd.append('text', $('#nx').value); fd.append('notify', $('#nn').checked ? 'true' : 'false');
    const f = $('#nm').files[0]; if (f) fd.append('media', f);
    $('#np').disabled = true;
    try { await api('/api/admin/news', { method: 'POST', form: fd }); toast(t('saved')); go('dash'); } catch (e) { toast(errMsg(e)); $('#np').disabled = false; }
  };
  document.querySelectorAll('[data-del]').forEach(b => b.onclick = async () => { if (await confirmBox(t('del') + '?')) { await api('/api/admin/news/' + b.dataset.del, { method: 'DELETE' }); go('dash'); } });
}

/* ---------------- Testlar ---------------- */
async function vTests() {
  app.innerHTML = header() + `<div class="seg"><button data-sub="new" class="${A.sub === 'new' ? 'on' : ''}">🆕 ${esc(t('new_test'))}</button><button data-sub="end" class="${A.sub === 'end' ? 'on' : ''}">🏁 ${esc(t('end_test'))}</button></div><div id="sub"></div>`;
  bindHeader();
  document.querySelectorAll('[data-sub]').forEach(b => b.onclick = () => { A.sub = b.dataset.sub; vTests(); });
  if (A.sub === 'new') newTestForm(); else await endTests();
}
const keyDone = q => q >= 36 ? !!(A.key[q] && A.key[q].a && A.key[q].b) : !!A.key[q];
const keyCount = () => { let c = 0; for (let q = 1; q <= 45; q++) if (keyDone(q)) c++; return c; };
function keyRow(q) {
  const a = A.key[q];
  if (q <= 35) return `<div class="qrow ${a ? 'done' : ''}" id="k${q}"><div class="qn">${q}</div><div class="opts">${(q <= 32 ? 'ABCD' : 'ABCDEF').split('').map(o => `<button class="bub ${a === o ? 'sel' : ''}" data-q="${q}" data-v="${o}">${o}</button>`).join('')}</div></div>`;
  return `<div class="qrow open ${keyDone(q) ? 'done' : ''}" id="k${q}"><div class="qn">${q}</div>${['a', 'b'].map(p => `<div class="part"><b>${p})</b><input data-q="${q}" data-p="${p}" maxlength="120" value="${esc((a && a[p]) || '')}"></div>`).join('')}</div>`;
}
function newTestForm() {
  const rng = (a, b) => Array.from({ length: b - a + 1 }, (_, i) => keyRow(a + i)).join('');
  $('#sub').innerHTML = `<div class="sheetbar"><div class="between"><b>📋 ${esc(t('answer_key'))}</b><span>${esc(t('marked'))}: <b id="kc">${keyCount()}</b>/45</span></div><div class="prog"><i id="kp" style="width:${keyCount() / 45 * 100}%"></i></div></div>
  <div class="sec">1–32 (A–D)</div>${rng(1, 32)}<div class="sec">33–35 (A–F)</div>${rng(33, 35)}<div class="sec">36–45 (a, b)</div><div class="muted" style="margin-bottom:8px">${esc(t('open_hint'))}</div>${rng(36, 45)}
  <div class="card" style="margin-top:14px"><label>${esc(t('code'))}</label><div class="row"><input id="tc" inputmode="numeric" maxlength="10" placeholder="${esc(t('code_ph'))}" style="flex:4"><button class="btn ghost" id="rnd" style="flex:1">🎲</button></div>
    <label>${esc(t('test_title'))}</label><input id="tt"><label>${esc(t('pdf_opt'))}</label><input type="file" id="tp" accept="application/pdf,.pdf">
    <button class="btn" id="go" style="margin-top:14px">${esc(t('start_test'))}</button></div>`;
  const upd = q => { const r = $('#k' + q); r.classList.toggle('done', keyDone(q)); $('#kc').textContent = keyCount(); $('#kp').style.width = keyCount() / 45 * 100 + '%'; };
  app.onclick = e => {
    const b = e.target.closest('.bub');
    if (b) { const q = +b.dataset.q; A.key[q] = b.dataset.v; $('#k' + q).outerHTML = keyRow(q); upd(q); }
  };
  app.oninput = e => {
    const i = e.target; if (!i.dataset.p) return; const q = +i.dataset.q; A.key[q] = A.key[q] || {}; A.key[q][i.dataset.p] = i.value.trim(); upd(q);
  };
  $('#tc').oninput = e => e.target.value = e.target.value.replace(/\D/g, '');
  $('#rnd').onclick = () => $('#tc').value = String(Math.floor(100000 + Math.random() * 900000));
  $('#go').onclick = async () => {
    const code = $('#tc').value.trim();
    if (keyCount() < 45) return toast(t('fill_all') + ` (${keyCount()}/45)`);
    if (!/^\d{3,10}$/.test(code)) return toast(t('code_digits'));
    const fd = new FormData(); fd.append('code', code); fd.append('title', $('#tt').value); fd.append('answers', JSON.stringify(A.key));
    const f = $('#tp').files[0]; if (f) fd.append('pdf', f);
    $('#go').disabled = true;
    try { await api('/api/admin/tests', { method: 'POST', form: fd }); A.key = {}; A.sub = 'end'; toast(t('started_ok'), 3500); vTests(); }
    catch (e) { toast(errMsg(e), 3500); $('#go').disabled = false; }
  };
}
async function endTests() {
  const list = await api('/api/admin/tests');
  const box = $('#sub'); app.onclick = null; app.oninput = null;
  if (!list.length) { box.innerHTML = `<div class="empty"><i>📭</i>${esc(t('no_tests'))}</div>`; return; }
  box.innerHTML = `<input type="file" id="pdfin" accept="application/pdf,.pdf" hidden>` + list.map(x => `<div class="card">
    <div class="between"><div><b>🔑 ${esc(x.code)}</b> ${x.title ? '· ' + esc(x.title) : ''}</div><span class="badge ${x.status === 'active' ? 'act' : 'ok'}">${esc(t(x.status === 'active' ? 'status_active' : 'status_fin'))}</span></div>
    <div class="muted" style="margin:6px 0">${x.status === 'active' ? `⏱ ${esc(t('active_for'))}: <b>${fmtElapsed(x.elapsed_sec)}</b> · ${esc(t('left'))}: <b>${fmtClock(x.time_left)}</b>` : fmtDate(x.finished_at)} · 👥 ${x.participants} ${x.has_pdf ? '· 📄' : ''}</div>
    <div class="row">${x.status === 'active' ? `<button class="btn danger sm" data-fin="${x.id}">🏁 ${esc(t('finish'))}</button>` : ''}<button class="btn ghost sm" data-pdf="${x.id}">${esc(t('upload_pdf'))}</button></div></div>`).join('');
  let pdfTarget = null;
  document.querySelectorAll('[data-pdf]').forEach(b => b.onclick = () => { pdfTarget = b.dataset.pdf; $('#pdfin').click(); });
  $('#pdfin').onchange = async e => {
    const f = e.target.files[0]; if (!f || !pdfTarget) return; const fd = new FormData(); fd.append('pdf', f);
    try { await api(`/api/admin/tests/${pdfTarget}/pdf`, { method: 'POST', form: fd }); toast(t('pdf_sent'), 3500); endTests(); } catch (er) { toast(errMsg(er)); }
    e.target.value = '';
  };
  document.querySelectorAll('[data-fin]').forEach(b => b.onclick = async () => {
    if (!(await confirmBox(t('confirm_finish')))) return;
    try { await api(`/api/admin/tests/${b.dataset.fin}/finish`, { method: 'POST' }); toast(t('finished_ok'), 3500); endTests(); } catch (e) { toast(errMsg(e)); }
  });
}

/* ---------------- Foydalanuvchilar ---------------- */
let USERS = { test: null, q: '' };
async function vUsers() {
  const tests = await api('/api/admin/tests');
  app.innerHTML = header() + `<div class="chips"><button class="chip ${!USERS.test ? 'on' : ''}" data-t="">${esc(t('all'))}</button>${tests.map(x => `<button class="chip ${USERS.test == x.id ? 'on' : ''}" data-t="${x.id}">🔑 ${esc(x.code)}</button>`).join('')}</div>
  ${USERS.test ? '' : `<input id="q" placeholder="${esc(t('search'))}" value="${esc(USERS.q)}" style="margin-bottom:12px">`}<div id="ulist">${spinner()}</div>`;
  bindHeader();
  document.querySelectorAll('[data-t]').forEach(b => b.onclick = () => { USERS.test = b.dataset.t || null; vUsers(); });
  if (USERS.test) {
    const r = await api(`/api/admin/tests/${USERS.test}/results`);
    $('#ulist').innerHTML = `<div class="card hero"><b>🔑 ${esc(r.test.code)}</b><div>${r.rows.length} ${esc(t('took'))}</div></div>` + lbHtml(r.rows);
    bindLb();
  } else {
    let timer; const load = async () => {
      const r = await api('/api/admin/users?q=' + encodeURIComponent(USERS.q));
      $('#ulist').innerHTML = `<div class="muted" style="margin-bottom:8px">${esc(t('total'))}: <b>${r.total}</b></div>` + (r.users.length ? r.users.map(u => `<div class="item" data-u="${u.id}">${avatar(u)}<div class="grow"><b>${esc(u.name)}</b><span class="muted">${u.username ? '@' + esc(u.username) : ''} · ${esc(u.region || '')}</span>
        <div class="muted">📝 ${u.tests} · ${esc(t('avg'))}: ${u.avg != null && u.graded ? u.avg + '%' : '—'}</div></div>${u.overall_rank ? `<div class="rank ${u.overall_rank <= 3 ? 'r' + u.overall_rank : ''}">${u.overall_rank}</div>` : ''}</div>`).join('') : `<div class="empty"><i>👥</i>${esc(t('no_users'))}</div>`);
      document.querySelectorAll('[data-u]').forEach(el => el.onclick = () => openUser(el.dataset.u));
    };
    $('#q').oninput = e => { USERS.q = e.target.value; clearTimeout(timer); timer = setTimeout(load, 350); };
    await load();
  }
}
//function lbHtml(rows) {
//  if (!rows.length) return `<div class="empty"><i>📭</i>${esc(t('no_rows'))}</div>`;
//  return rows.map(r => `<div class="item" data-u="${r.user_id}"><div class="rank ${r.rank <= 3 ? 'r' + r.rank : ''}">${r.rank}</div>${r.selfie ? `<img class="avatar" src="${esc(r.selfie)}">` : '<div class="avatar">👤</div>'}
//    <div class="grow"><b>${esc(r.name)}</b><span class="muted">${esc(r.username)} · ${esc(t('correct'))}: ${r.correct}/45 · ⏱ ${fmtDur(r.time_sec)}</span></div><div style="text-align:right"><b>${r.percent}%</b><br>${levelBadge(r.level)}</div></div>`).join('');
//}

function lbHtml(rows) {
  if (!rows.length) return `<div class="empty"><i>📭</i>${esc(t('no_rows'))}</div>`;
  return rows.map(r => `<div class="item" data-u="${r.user_id}"><div class="rank ${r.rank <= 3 ? 'r' + r.rank : ''}">${r.rank}</div>${avatar(r)}
    <div class="grow"><b>${esc(r.name)}</b><span class="muted">${esc(r.username)} · ${esc(t('correct'))}: ${r.correct}/45 · ⏱ ${fmtDur(r.time_sec)}</span></div><div style="text-align:right"><b>${r.percent}%</b><br>${levelBadge(r.level)}</div></div>`).join('');
}


function bindLb() { document.querySelectorAll('#ulist [data-u], #sheet [data-u]').forEach(el => el.onclick = () => openUser(el.dataset.u)); }
async function openUser(id) {
  const sh = openSheet(spinner());
  try {
    const r = await api('/api/admin/users/' + id), u = r.user, g = r.agg || {};
    sh.innerHTML = `<div class="between"><h2 style="margin:0">${esc(r.name)}</h2><button class="icon-btn" id="cl">✕</button></div>
    <div class="card profile-head" style="margin-top:12px">${avatar(u)}<div class="muted">${u.username ? '@' + esc(u.username) : ''}</div>${g.overall_rank ? `<div style="margin-top:6px">🏆 ${esc(t('overall'))}: <b>${g.overall_rank}</b> · ${esc(t('avg'))}: <b>${g.avg}%</b> · ${esc(t('best'))}: <b>${g.best}%</b></div>` : ''}</div>
    <div class="card"><div class="kv"><span>${esc(t('phone'))}</span><b>${esc(u.phone || '—')}</b></div><div class="kv"><span>${esc(t('age'))}</span><b>${u.age ?? '—'}</b></div>
      <div class="kv"><span>${esc(t('loc'))}</span><b>${esc([u.republic, u.region, u.district].filter(Boolean).join(', ') || '—')}</b></div>
      <div class="kv"><span>${esc(t('chat_id'))}</span><b>${u.chat_id}</b></div><div class="kv"><span>${esc(t('reg_at'))}</span><b>${fmtDate(u.created_at)}</b></div></div>
    <h3>📝 ${esc(t('attempts_list'))} (${r.attempts.length})</h3>${r.attempts.length ? r.attempts.map(a => `<div class="card"><div class="between"><b>🔑 ${esc(a.code)}</b>${a.status === 'graded' ? `<b>${a.percent}% ${levelBadge(a.level)}</b>` : `<span class="badge wait">${esc(t('pending'))}</span>`}</div>
      ${a.status === 'graded' ? `<div class="muted" style="margin-top:6px">🏆 ${a.rank} ${esc(t('place'))} / ${a.participants} · ${esc(t('correct'))}: ${a.correct}/45 · ⏱ ${fmtDur(a.time_sec)}</div>` : ''}</div>`).join('') : `<div class="empty">${esc(t('no_rows'))}</div>`}
    <button class="btn ghost" onclick="closeSheet()">${esc(t('close'))}</button>`;
    $('#cl').onclick = closeSheet;
  } catch (e) { sh.innerHTML = `<div class="empty">${esc(errMsg(e))}</div>`; }
}

/* ---------------- Natijalar ---------------- */
async function vRes() {
  const list = (await api('/api/admin/tests')).filter(x => x.status === 'finished');
  app.innerHTML = header() + `<h2>🏆 ${esc(t('finished_tests'))}</h2>` + (list.length ? list.map(x => { const s = x.stats || {}; return `<div class="item" data-rt="${x.id}"><div class="avatar">🏁</div><div class="grow"><b>🔑 ${esc(x.code)} ${esc(x.title || '')}</b><span class="muted">${fmtDate(x.finished_at)}</span>
    <div class="muted">👥 ${s.participants || 0} · ${esc(t('avg_pct'))}: ${s.avg ?? 0}% · 🎓 ${s.certs || 0}</div></div></div>`; }).join('') : `<div class="empty"><i>📭</i>${esc(t('no_rows'))}</div>`);
  bindHeader();
  document.querySelectorAll('[data-rt]').forEach(el => el.onclick = async () => {
    const sh = openSheet(spinner());
    try {
      const r = await api(`/api/admin/tests/${el.dataset.rt}/results`), s = r.test.stats || {};
      sh.innerHTML = `<div class="between"><h2 style="margin:0">🔑 ${esc(r.test.code)}</h2><button class="icon-btn" id="cl">✕</button></div>
      <div class="card hero" style="margin-top:12px"><div>👥 ${s.participants || 0} ${esc(t('took'))}</div><div>${esc(t('avg_pct'))}: <b>${s.avg ?? 0}%</b> · ${esc(t('best'))}: <b>${s.max ?? 0}%</b></div><div>🎓 ${esc(t('cert_count'))}: <b>${s.certs || 0}</b></div></div>
      <button class="btn ghost" id="rep" style="margin-bottom:12px">${esc(t('report'))}</button><div id="ulist">${lbHtml(r.rows)}</div>`;
      $('#cl').onclick = closeSheet; $('#rep').onclick = () => dl(`/api/admin/tests/${r.test.id}/report`, `test_${r.test.code}.pdf`);
      bindLb();
    } catch (e) { sh.innerHTML = `<div class="empty">${esc(errMsg(e))}</div>`; }
  });
}

/* ---------------- Sozlamalar ---------------- */
async function vSet() {
  const s = await api('/api/admin/settings'); A.me = s.me;
  const langBtns = (attr, cur) => `<div class="seg" style="margin:0">${[['uz', "🇺🇿 O'zbekcha"], ['ru', '🇷🇺 Русский'], ['en', '🇬🇧 English']].map(([c, n]) => `<button ${attr}="${c}" class="${cur === c ? 'on' : ''}">${n}</button>`).join('')}</div>`;
  const dark = document.documentElement.getAttribute('data-theme') === 'dark';
  app.innerHTML = header() + `<div class="card"><h3>👮 ${esc(t('admins'))}</h3>${s.admins.map(a => `<div class="kv"><span>${esc(a.name)} ${a.username ? '@' + esc(a.username) : ''}<br><small>${a.chat_id}</small></span>${a.env ? '<b>⭐️</b>' : `<button class="btn danger sm" data-rm="${a.chat_id}">${esc(t('remove'))}</button>`}</div>`).join('')}
    <label>${esc(t('add_admin'))}</label><div class="row"><input id="aid" inputmode="numeric" placeholder="123456789" style="flex:3"><button class="btn sm" id="aadd" style="flex:1">${esc(t('add'))}</button></div></div>
  <div class="card"><h3>🌐 ${esc(t('lang_admin'))}</h3>${langBtns('data-al', s.admin_lang)}<h3 style="margin-top:14px">👥 ${esc(t('lang_default'))}</h3>${langBtns('data-dl', s.default_lang)}
    <h3 style="margin-top:14px">⏱ ${esc(t('duration'))}</h3><div class="row"><input id="dur" type="number" min="10" max="600" value="${s.duration_min}" style="flex:3"><button class="btn sm" id="dsave" style="flex:1">${esc(t('save'))}</button></div>
    <h3 style="margin-top:14px">🎨 ${esc(t('theme'))}</h3><div class="seg" style="margin:0"><button data-th="light" class="${!dark ? 'on' : ''}">☀️</button><button data-th="dark" class="${dark ? 'on' : ''}">🌙</button></div></div>
  <div class="card"><h3>🎓 ${esc(t('cert_tpl'))}</h3><div class="muted">${esc(t('cert_hint'))}</div>
    <input type="file" id="tpl" accept="image/*" hidden><div class="row" style="margin-top:10px"><button class="btn" id="tplb">${esc(t('upload'))}</button><button class="btn ghost" id="tplr">${esc(t('reset'))}</button></div>
    <button class="btn ghost" id="prev" style="margin-top:8px">👁 ${esc(t('preview'))}</button><img id="pimg" class="certimg" style="display:none;margin-top:10px"></div>`;
  bindHeader();
  const put = async body => { try { await api('/api/admin/settings', { method: 'PUT', json: body }); toast(t('saved')); } catch (e) { toast(errMsg(e)); } };
  document.querySelectorAll('[data-al]').forEach(b => b.onclick = async () => { await put({ admin_lang: b.dataset.al }); LANG = b.dataset.al; renderTabbar(); vSet(); });
  document.querySelectorAll('[data-dl]').forEach(b => b.onclick = async () => { await put({ default_lang: b.dataset.dl }); vSet(); });
  document.querySelectorAll('[data-th]').forEach(b => b.onclick = () => { applyTheme(b.dataset.th); vSet(); });
  $('#dsave').onclick = () => put({ duration_min: parseInt($('#dur').value) });
  $('#aadd').onclick = async () => {
    const v = parseInt($('#aid').value); if (!v) return;
    try { await api('/api/admin/admins', { method: 'POST', json: { chat_id: v } }); toast(t('saved')); vSet(); } catch (e) { toast(errMsg(e)); }
  };
  document.querySelectorAll('[data-rm]').forEach(b => b.onclick = async () => {
    if (!(await confirmBox(t('remove') + '?'))) return;
    try { await api('/api/admin/admins/' + b.dataset.rm, { method: 'DELETE' }); vSet(); } catch (e) { toast(errMsg(e)); }
  });
  $('#tplb').onclick = () => $('#tpl').click();
  $('#tpl').onchange = async e => {
    const f = e.target.files[0]; if (!f) return; const fd = new FormData(); fd.append('file', f);
    try { await api('/api/admin/settings/certificate-template', { method: 'POST', form: fd }); toast(t('saved')); $('#prev').click(); } catch (er) { toast(errMsg(er)); }
  };
  $('#tplr').onclick = async () => { await api('/api/admin/settings/certificate-template', { method: 'DELETE' }); toast(t('saved')); $('#prev').click(); };
  $('#prev').onclick = async () => { try { const im = $('#pimg'); im.src = await blobUrl('/api/admin/settings/certificate-preview?_=' + Date.now()); im.style.display = 'block'; } catch (e) { toast(t('err')); } };
}

/* ---------------- Boshlash ---------------- */
(async function boot() {
  try { const s = await api('/api/admin/settings'); LANG = s.admin_lang || 'uz'; A.me = s.me; }
  catch (e) { app.innerHTML = `<div class="empty"><i>⛔️</i>${esc(t('no_access'))}</div>`; return; }
  document.documentElement.lang = LANG;
  go('dash');
})();
