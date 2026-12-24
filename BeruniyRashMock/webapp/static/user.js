/* BeruniyRashMock - foydalanuvchi Mini App */
const I = {
uz: {
  nav_dash:'Bosh sahifa', nav_test:'Milliy sertifikat', nav_res:'Natijalarim', nav_cert:'Sertifikatlarim', nav_prof:'Profil',
  hello:'Salom', stat_tests:'Testlar', stat_best:'Eng yaxshi', stat_avg:"O'rtacha", stat_certs:'Sertifikatlar',
  tip:'Kun maslahati', active_tests:'Faol testlar', start:'Boshlash', done:'Topshirilgan', news:'Yangiliklar', no_news:"Hozircha yangiliklar yo'q",
  recent:"So'nggi natijalar", no_results:"Hali test ishlamagansiz", nat_title:'Milliy sertifikat', nat_sub:'Faol test kodini kiriting',
  code_ph:'Test kodi (faqat raqam)', check:'Tekshirish', not_found:"❌ Bunday kodli test yo'q", inactive:'⛔️ Bu test faol emas',
  found_active:'✅ Test faol!', begin:'Testni boshlash', resume:'Davom ettirish', already_sub:"Siz bu testni topshirgansiz. Natijani «Natijalarim» bo'limidan ko'rasiz.",
  marked:'Belgilangan', unmarked:'Belgilanmagan', finish_test:'Testni yakunlash', confirm_finish:'Belgilanmagan savollar: {n}. Testni yakunlaysizmi? Qaytib bo‘lmaydi.',
  locked:'🔒 Javob belgilangan, o‘zgartirib bo‘lmaydi', saved:'Saqlandi 🔒', save:'Saqlash', sec_4:'1–32 savollar (A–D)', sec_6:'33–35 savollar (A–F)', sec_open:'36–45 savollar (yopiq, maks 30 belgi)',
  fin_title:'Test yakunlandi!', fin_text:"Natijangizni test vaqti tugagach «Natijalarim» bo'limidan ko'rasiz.", to_results:'Natijalarim', expired:'⏰ Vaqt tugadi',
  st_progress:'Jarayonda', st_wait:'Natija kutilmoqda', st_graded:'Tayyor', rank:"O'rin", correct:"To'g'ri javoblar", score:'Ball', time_spent:'Sarflangan vaqt',
  issued:'Berilgan sana', expires:'Amal qilish muddati', view_cert:"🎓 Sertifikatni ko'rish", close:'Yopish', your_ans:'Sizning javobingiz', right_ans:"To'g'ri javob",
  pending:"Natija test yakunlangandan keyin chiqadi", certs_title:'Sertifikatlarim', no_certs:"Hali sertifikat yo'q. C darajadan boshlab sertifikat beriladi.", download:'Yuklab olish',
  level:'Daraja', res_title:'Natijalarim', no_level:'Sertifikatsiz', prof_title:'Profil', first_name:'Ism', last_name:'Familiya', age:'Yosh', republic:'Respublika', region:'Viloyat', district:'Tuman',
  phone:'Telefon', chat_id:'Chat ID', username:'Username', username_note:'Username Telegramdan avtomatik yangilanadi', photo:"📷 Rasmni o'zgartirish", language:'Til', theme:'Mavzu', dark:'🌙 Tungi', light:'☀️ Kunduzgi',
  save_changes:"Saqlash", saved_ok:'✅ Saqlandi', err:'Xatolik yuz berdi', reg_needed:"Avval botda ro'yxatdan o'ting (/start).", pdf:'📄 Test PDF', test_code:'Test kodi', no_tg:"Iltimos, Telegram bot orqali oching.",
  q:'Savol', part:'qism', duration:'Davomiyligi', min:'daq', of:'dan', participants:'ishtirokchi', answered_all:'Hammasi belgilandi', tg_cert:'Sertifikat', retry:'Qayta urinish', mot:'Motivatsiya'
},
ru: {
  nav_dash:'Главная', nav_test:'Нац. сертификат', nav_res:'Результаты', nav_cert:'Сертификаты', nav_prof:'Профиль',
  hello:'Привет', stat_tests:'Тесты', stat_best:'Лучший', stat_avg:'Средний', stat_certs:'Сертификаты',
  tip:'Совет дня', active_tests:'Активные тесты', start:'Начать', done:'Сдан', news:'Новости', no_news:'Пока новостей нет',
  recent:'Последние результаты', no_results:'Вы ещё не решали тесты', nat_title:'Национальный сертификат', nat_sub:'Введите код активного теста',
  code_ph:'Код теста (только цифры)', check:'Проверить', not_found:'❌ Теста с таким кодом нет', inactive:'⛔️ Этот тест не активен',
  found_active:'✅ Тест активен!', begin:'Начать тест', resume:'Продолжить', already_sub:'Вы уже сдали этот тест. Результат в разделе «Результаты».',
  marked:'Отмечено', unmarked:'Не отмечено', finish_test:'Завершить тест', confirm_finish:'Не отмечено вопросов: {n}. Завершить тест? Вернуться будет нельзя.',
  locked:'🔒 Ответ уже отмечен, изменить нельзя', saved:'Сохранено 🔒', save:'Сохранить', sec_4:'Вопросы 1–32 (A–D)', sec_6:'Вопросы 33–35 (A–F)', sec_open:'Вопросы 36–45 (открытые, макс. 30 символов)',
  fin_title:'Тест завершён!', fin_text:'Результат появится в разделе «Результаты» после окончания теста.', to_results:'Результаты', expired:'⏰ Время вышло',
  st_progress:'В процессе', st_wait:'Ожидание результата', st_graded:'Готово', rank:'Место', correct:'Верных ответов', score:'Балл', time_spent:'Затрачено времени',
  issued:'Дата выдачи', expires:'Срок действия', view_cert:'🎓 Открыть сертификат', close:'Закрыть', your_ans:'Ваш ответ', right_ans:'Правильный ответ',
  pending:'Результат появится после завершения теста', certs_title:'Мои сертификаты', no_certs:'Сертификатов пока нет. Сертификат выдаётся с уровня C.', download:'Скачать',
  level:'Уровень', res_title:'Мои результаты', no_level:'Без сертификата', prof_title:'Профиль', first_name:'Имя', last_name:'Фамилия', age:'Возраст', republic:'Республика', region:'Область', district:'Район',
  phone:'Телефон', chat_id:'Chat ID', username:'Username', username_note:'Username обновляется из Telegram автоматически', photo:'📷 Сменить фото', language:'Язык', theme:'Тема', dark:'🌙 Тёмная', light:'☀️ Светлая',
  save_changes:'Сохранить', saved_ok:'✅ Сохранено', err:'Произошла ошибка', reg_needed:'Сначала зарегистрируйтесь в боте (/start).', pdf:'📄 PDF теста', test_code:'Код теста', no_tg:'Откройте через Telegram-бота.',
  q:'Вопрос', part:'часть', duration:'Длительность', min:'мин', of:'из', participants:'участников', answered_all:'Всё отмечено', tg_cert:'Сертификат', retry:'Повторить', mot:'Мотивация'
},
en: {
  nav_dash:'Home', nav_test:'National cert.', nav_res:'Results', nav_cert:'Certificates', nav_prof:'Profile',
  hello:'Hello', stat_tests:'Tests', stat_best:'Best', stat_avg:'Average', stat_certs:'Certificates',
  tip:'Tip of the day', active_tests:'Active tests', start:'Start', done:'Submitted', news:'News', no_news:'No news yet',
  recent:'Recent results', no_results:"You haven't taken any test yet", nat_title:'National certificate', nat_sub:'Enter an active test code',
  code_ph:'Test code (digits only)', check:'Check', not_found:'❌ No test with this code', inactive:'⛔️ This test is not active',
  found_active:'✅ Test is active!', begin:'Start test', resume:'Resume', already_sub:'You have already submitted this test. See the result in «Results».',
  marked:'Marked', unmarked:'Unmarked', finish_test:'Finish test', confirm_finish:'Unanswered questions: {n}. Finish the test? This cannot be undone.',
  locked:'🔒 Answer is locked and cannot be changed', saved:'Saved 🔒', save:'Save', sec_4:'Questions 1–32 (A–D)', sec_6:'Questions 33–35 (A–F)', sec_open:'Questions 36–45 (open, max 30 chars)',
  fin_title:'Test finished!', fin_text:'You will see your result in «Results» after the test ends.', to_results:'Results', expired:'⏰ Time is up',
  st_progress:'In progress', st_wait:'Awaiting result', st_graded:'Ready', rank:'Rank', correct:'Correct answers', score:'Score', time_spent:'Time spent',
  issued:'Issued', expires:'Valid until', view_cert:'🎓 View certificate', close:'Close', your_ans:'Your answer', right_ans:'Correct answer',
  pending:'Result will appear after the test ends', certs_title:'My certificates', no_certs:'No certificates yet. Certificates start from level C.', download:'Download',
  level:'Level', res_title:'My results', no_level:'No certificate', prof_title:'Profile', first_name:'First name', last_name:'Last name', age:'Age', republic:'Republic', region:'Region', district:'District',
  phone:'Phone', chat_id:'Chat ID', username:'Username', username_note:'Username is synced from Telegram automatically', photo:'📷 Change photo', language:'Language', theme:'Theme', dark:'🌙 Dark', light:'☀️ Light',
  save_changes:'Save', saved_ok:'✅ Saved', err:'Something went wrong', reg_needed:'Please register in the bot first (/start).', pdf:'📄 Test PDF', test_code:'Test code', no_tg:'Please open via the Telegram bot.',
  q:'Question', part:'part', duration:'Duration', min:'min', of:'of', participants:'participants', answered_all:'All marked', tg_cert:'Certificate', retry:'Retry', mot:'Motivation'
}};
let LANG = 'uz';
const t = (k, p) => { let s = (I[LANG] && I[LANG][k]) || I.uz[k] || k; if (p) for (const x in p) s = s.replace('{' + x + '}', p[x]); return s; };
const S = { me: null, tab: 'dash', exam: null, prefill: QS.get('test') || '', timer: null };
const app = $('#app');
const TABS = [['dash', '🏠', 'nav_dash'], ['nat', '📝', 'nav_test'], ['res', '📊', 'nav_res'], ['certs', '🎓', 'nav_cert'], ['prof', '👤', 'nav_prof']];

function renderTabbar() {
  $('#tabbar').innerHTML = TABS.map(([id, ic, k]) => `<button data-tab="${id}" class="${S.tab === id ? 'on' : ''}"><i>${ic}</i>${esc(t(k))}</button>`).join('');
  document.querySelectorAll('#tabbar button').forEach(b => b.onclick = () => go(b.dataset.tab));
}
function header() {
  const dark = document.documentElement.getAttribute('data-theme') === 'dark';
  return `<div class="top"><div class="brand"><div class="logo">🎓</div>BeruniyRashMock</div><button class="icon-btn" id="themeBtn">${dark ? '☀️' : '🌙'}</button></div>`;
}
function bindHeader() { const b = $('#themeBtn'); if (b) b.onclick = () => { toggleTheme(); b.textContent = document.documentElement.getAttribute('data-theme') === 'dark' ? '☀️' : '🌙'; }; }
function stopTimer() { if (S.timer) { clearInterval(S.timer); S.timer = null; } }

async function go(tab) {
  stopTimer(); closeSheet(); S.tab = tab; renderTabbar(); window.scrollTo(0, 0);
  app.onclick = app.oninput = app.onkeydown = null;
  app.innerHTML = header() + spinner(); bindHeader();
  try {
    if (tab === 'dash') await vDash();
    else if (tab === 'nat') await vNat();
    else if (tab === 'res') await vRes();
    else if (tab === 'certs') await vCerts();
    else await vProf();
  } catch (e) { app.innerHTML = header() + `<div class="empty"><i>⚠️</i>${esc(t('err'))}<br><br><button class="btn sm" onclick="go('${tab}')">${esc(t('retry'))}</button></div>`; bindHeader(); }
}

/* ---------------- Dashboard ---------------- */
function resultItem(r) {
  let right;
  if (r.status === 'graded') right = `<div class="ring" style="--v:${r.percent}"><span>${Math.round(r.percent)}%</span></div>`;
  else if (r.status === 'in_progress') right = `<span class="badge act">${esc(t('st_progress'))}</span>`;
  else right = `<span class="badge wait">${esc(t('st_wait'))}</span>`;
  const sub = r.status === 'graded'
    ? `${levelBadge(r.level) || `<span class="badge">${esc(t('no_level'))}</span>`} · ${esc(t('rank'))} ${r.rank}/${r.participants}`
    : esc(t('pending'));
  return `<div class="item" data-res="${r.id}" data-st="${r.status}" data-code="${esc(r.code)}" data-ts="${r.test_status}"><div class="avatar">📝</div><div class="grow"><b>${esc(t('test_code'))}: ${esc(r.code)}</b><span class="muted">${fmtDate(r.started_at)}</span><div class="muted" style="margin-top:3px">${sub}</div></div>${right}</div>`;
}
function bindResultItems() {
  document.querySelectorAll('[data-res]').forEach(el => el.onclick = () => {
    if (el.dataset.st === 'graded') openResult(el.dataset.res);
    else if (el.dataset.st === 'in_progress' && el.dataset.ts === 'active') { S.prefill = el.dataset.code; go('nat'); }
    else toast(t('pending'));
  });
}
async function vDash() {
  const d = await api('/api/dashboard'), u = S.me, s = d.stats;
  app.innerHTML = header() + `
  <div class="card hero"><div class="muted">${esc(t('hello'))},</div><h2 style="margin:2px 0 8px">${esc(fullName(u))} 👋</h2>
    <div class="muted">💡 ${esc(t('tip'))}</div><div style="margin-top:4px;font-weight:600">${esc(d.motivation)}</div></div>
  <div class="grid2" style="margin-bottom:12px">
    <div class="stat"><span>📝 ${esc(t('stat_tests'))}</span><b>${s.tests}</b></div>
    <div class="stat"><span>🏆 ${esc(t('stat_best'))}</span><b>${s.best != null ? s.best + '%' : '—'}</b></div>
    <div class="stat"><span>📈 ${esc(t('stat_avg'))}</span><b>${s.avg != null ? s.avg + '%' : '—'}</b></div>
    <div class="stat"><span>🎓 ${esc(t('stat_certs'))}</span><b>${s.certs}</b></div></div>
  ${d.active_tests.length ? `<h2>🔥 ${esc(t('active_tests'))}</h2>` + d.active_tests.map(x => `<div class="item" data-start="${esc(x.code)}"><div class="avatar">⏱</div><div class="grow"><b>${esc(x.code)} ${esc(x.title || '')}</b><span class="muted">${esc(t('duration'))}: ${x.duration_min} ${esc(t('min'))}</span></div>${x.done ? `<span class="badge ok">${esc(t('done'))}</span>` : `<span class="badge act">${esc(t('start'))} ▶</span>`}</div>`).join('') : ''}
  ${d.recent.length ? `<h2>📊 ${esc(t('recent'))}</h2>` + d.recent.map(resultItem).join('') : ''}
  <h2>📰 ${esc(t('news'))}</h2>${d.news.length ? d.news.map(newsHtml).join('') : `<div class="empty"><i>📰</i>${esc(t('no_news'))}</div>`}`;
  bindHeader(); bindResultItems();
  document.querySelectorAll('[data-start]').forEach(el => el.onclick = () => { S.prefill = el.dataset.start; go('nat'); });
}

/* ---------------- Milliy sertifikat: kod -> titul ---------------- */
async function vNat() {
  if (S.exam) return renderExam();
  app.innerHTML = header() + `<h2>📝 ${esc(t('nat_title'))}</h2>
  <div class="card"><div class="muted">${esc(t('nat_sub'))}</div>
  <input id="code" inputmode="numeric" pattern="[0-9]*" maxlength="10" placeholder="${esc(t('code_ph'))}" style="margin:10px 0;font-size:20px;text-align:center;letter-spacing:3px">
  <button class="btn" id="chk">${esc(t('check'))}</button></div><div id="chkres"></div>`;
  bindHeader();
  const inp = $('#code'); inp.oninput = () => inp.value = inp.value.replace(/\D/g, '');
  $('#chk').onclick = checkCode; inp.onkeydown = e => { if (e.key === 'Enter') checkCode(); };
  if (S.prefill) { inp.value = S.prefill; S.prefill = ''; checkCode(); }
}
async function checkCode() {
  const code = $('#code').value.trim(); if (!code) return;
  const box = $('#chkres'); box.innerHTML = spinner();
  try {
    const r = await api('/api/tests/check/' + encodeURIComponent(code));
    if (r.state === 'not_found') box.innerHTML = `<div class="card" style="text-align:center"><div class="big-ico">🔍</div><b>${esc(t('not_found'))}</b></div>`;
    else if (r.state === 'inactive') box.innerHTML = `<div class="card" style="text-align:center"><div class="big-ico">⛔️</div><b>${esc(t('inactive'))}</b></div>`;
    else {
      const a = r.attempt, done = a && a.status !== 'in_progress';
      box.innerHTML = `<div class="card"><div class="big-ico">✅</div><h3 style="text-align:center">${esc(t('found_active'))}</h3>
        <div class="kv"><span>${esc(t('test_code'))}</span><b>${esc(r.test.code)}</b></div>
        ${r.test.title ? `<div class="kv"><span>📝</span><b>${esc(r.test.title)}</b></div>` : ''}
        <div class="kv"><span>${esc(t('duration'))}</span><b>${r.test.duration_min} ${esc(t('min'))}</b></div>
        <div class="kv"><span>⏳</span><b>${fmtClock(r.test.time_left)}</b></div><br>
        ${done ? `<div class="muted" style="text-align:center">${esc(t('already_sub'))}</div>` : `<button class="btn" id="go">${esc(a ? t('resume') : t('begin'))} ▶</button>`}</div>`;
      if (!done) $('#go').onclick = () => startExam(code);
    }
  } catch (e) { box.innerHTML = `<div class="empty">${esc(t('err'))}</div>`; }
}
async function startExam(code) {
  try {
    const r = await api('/api/tests/' + encodeURIComponent(code) + '/start', { method: 'POST' });
    S.exam = { id: r.id, code: r.test.code, title: r.test.title, pdf: r.test.pdf_url, answers: r.answers || {}, deadline: Date.now() + r.time_left * 1000 };
    renderExam();
  } catch (e) {
    toast(e.detail === 'not_registered' ? t('reg_needed') : e.detail === 'already_submitted' ? t('already_sub') : e.detail === 'inactive' ? t('inactive') : t('err'));
  }
}
const isOpen = q => q >= 36;
function qDone(q) { const a = S.exam.answers[q]; return isOpen(q) ? !!(a && a.a && a.b) : !!a; }
function counts() { let d = 0; for (let q = 1; q <= 45; q++) if (qDone(q)) d++; return { done: d, left: 45 - d }; }
function rowHtml(q) {
  const a = S.exam.answers[q];
  if (!isOpen(q)) {
    const opts = (q <= 32 ? 'ABCD' : 'ABCDEF').split('');
    return `<div class="qrow ${a ? 'done' : ''}" id="q${q}"><div class="qn">${q}</div><div class="opts">${opts.map(o => `<button class="bub ${a === o ? 'sel' : ''} ${a ? 'lock' : ''}" data-q="${q}" data-v="${o}">${o}</button>`).join('')}</div></div>`;
  }
  const part = p => { const v = (a && a[p]) || ''; const ro = !!v;
    return `<div class="part"><b>${p})</b><input maxlength="60" data-q="${q}" data-p="${p}" value="${esc(v)}" ${ro ? 'readonly' : ''} placeholder="..."><span class="cnt">${v.length}/30</span>${ro ? '<span>🔒</span>' : `<button class="btn sm" data-save="${q}" data-p="${p}">✔</button>`}</div>`; };
  return `<div class="qrow open ${qDone(q) ? 'done' : ''}" id="q${q}"><div class="qn">${q}</div>${part('a')}${part('b')}</div>`;
}
function barHtml() {
  const c = counts();
  return `<div class="between"><b>🔑 ${esc(S.exam.code)}</b><span class="timer" id="timer">--:--:--</span></div>
  <div class="between" style="margin-top:6px;font-size:13px"><span>✅ ${esc(t('marked'))}: <b>${c.done}</b></span><span>⬜️ ${esc(t('unmarked'))}: <b>${c.left}</b></span></div>
  <div class="prog"><i style="width:${c.done / 45 * 100}%"></i></div>
  <div class="navgrid">${Array.from({ length: 45 }, (_, i) => `<a href="#q${i + 1}" class="${qDone(i + 1) ? 'done' : ''}" data-jump="${i + 1}">${i + 1}</a>`).join('')}</div>`;
}
function renderExam() {
  const rng = (a, b) => Array.from({ length: b - a + 1 }, (_, i) => rowHtml(a + i)).join('');
  app.innerHTML = header() + `<div class="sheetbar" id="bar">${barHtml()}</div>
  ${S.exam.pdf ? `<a class="btn ghost" style="display:block;text-align:center;text-decoration:none;margin-bottom:6px" href="${esc(S.exam.pdf)}" target="_blank">${esc(t('pdf'))}</a>` : ''}
  <div class="sec">${esc(t('sec_4'))}</div>${rng(1, 32)}<div class="sec">${esc(t('sec_6'))}</div>${rng(33, 35)}<div class="sec">${esc(t('sec_open'))}</div>${rng(36, 45)}
  <button class="btn ok" id="fin" style="margin-top:14px">🏁 ${esc(t('finish_test'))}</button>`;
  bindHeader(); bindExam(); startTimer();
}
function bindExam() {
  app.onclick = async e => {
    const b = e.target.closest('.bub'), sv = e.target.closest('[data-save]'), j = e.target.closest('[data-jump]');
    if (j) { e.preventDefault(); const r = $('#q' + j.dataset.jump); r && r.scrollIntoView({ behavior: 'smooth', block: 'start' }); return; }
    if (b) { if (S.exam.answers[b.dataset.q]) return toast(t('locked')); await sendAnswer(+b.dataset.q, b.dataset.v); }
    if (sv) { const q = sv.dataset.save, p = sv.dataset.p, inp = $(`input[data-q="${q}"][data-p="${p}"]`); const v = inp.value.trim(); if (!v) return; await sendAnswer(+q, v, p); }
    if (e.target.id === 'fin') finishExam();
  };
  app.oninput = e => { const i = e.target; if (i.dataset && i.dataset.p) i.nextElementSibling.textContent = i.value.length + '/30'; };
  app.onkeydown = e => { const i = e.target; if (e.key === 'Enter' && i.dataset && i.dataset.p) { const bt = i.parentElement.querySelector('[data-save]'); bt && bt.click(); } };
}
async function sendAnswer(q, value, part) {
  try {
    const r = await api(`/api/attempts/${S.exam.id}/answer`, { method: 'POST', json: { q, value, part } });
    S.exam.answers = r.answers; toast(t('saved'), 900);
  } catch (e) {
    if (e.detail === 'locked') toast(t('locked'));
    else if (e.detail === 'expired' || e.detail === 'closed') return examOver();
    else toast(t('err'));
    return;
  }
  const row = $('#q' + q); if (row) row.outerHTML = rowHtml(q);
  $('#bar').innerHTML = barHtml();
}
function startTimer() {
  stopTimer();
  const tick = () => {
    const left = Math.ceil((S.exam.deadline - Date.now()) / 1000), el = $('#timer');
    if (el) { el.textContent = fmtClock(left); el.classList.toggle('low', left < 300); }
    if (left <= 0) examOver();
  };
  tick(); S.timer = setInterval(tick, 1000);
}
function examOver() { stopTimer(); S.exam = null; toast(t('expired'), 4000); go('res'); }
async function finishExam() {
  const c = counts();
  if (!(await confirmBox(t('confirm_finish', { n: c.left })))) return;
  try { await api(`/api/attempts/${S.exam.id}/finish`, { method: 'POST' }); } catch (e) { return toast(t('err')); }
  stopTimer(); S.exam = null; app.onclick = null; app.oninput = null; app.onkeydown = null;
  app.innerHTML = header() + `<div class="card" style="text-align:center;padding:30px 16px"><div class="big-ico">🏁</div><h2>${esc(t('fin_title'))}</h2><p class="muted">${esc(t('fin_text'))}</p><button class="btn" id="toRes">${esc(t('to_results'))}</button></div>`;
  bindHeader(); $('#toRes').onclick = () => go('res');
}

/* ---------------- Natijalarim ---------------- */
async function vRes() {
  const list = await api('/api/results');
  app.innerHTML = header() + `<h2>📊 ${esc(t('res_title'))}</h2>` + (list.length ? list.map(resultItem).join('') : `<div class="empty"><i>📭</i>${esc(t('no_results'))}</div>`);
  bindHeader(); bindResultItems();
}
function detailRow(d) {
  if (d.type === 'choice') {
    return `<div class="dq"><b>${d.q}.</b> ${d.ok ? '<span class="q-ok">✅</span> ' + esc(d.user) : `<span class="q-bad">❌</span> ${esc(t('your_ans'))}: <b>${esc(d.user || '—')}</b><br><span class="muted">${esc(t('right_ans'))}: </span><b class="q-ok">${esc(d.correct)}</b>`}</div>`;
  }
  return `<div class="dq"><b>${d.q}.</b> ${d.ok ? '✅' : ''}` + d.parts.map(p => `<div style="margin-left:22px">${p.part}) ${p.ok ? '<span class="q-ok">✅</span> ' + esc(p.user) : `<span class="q-bad">❌</span> <b>${esc(p.user || '—')}</b> <span class="muted">→ ${esc(t('right_ans'))}:</span> <b class="q-ok">${esc(p.correct)}</b>`}</div>`).join('') + '</div>';
}
async function openResult(id) {
  const sh = openSheet(spinner());
  try {
    const r = await api('/api/results/' + id);
    sh.innerHTML = `<div class="between"><h2 style="margin:0">${esc(t('test_code'))}: ${esc(r.code)}</h2><button class="icon-btn" id="cl">✕</button></div>
    <div class="card" style="margin-top:12px"><div class="row" style="gap:14px"><div class="ring" style="--v:${r.percent};width:84px;height:84px;flex:none"><span style="font-size:18px">${r.percent}%</span></div>
      <div style="flex:3"><div>${esc(t('level'))}: ${levelBadge(r.level) || `<span class="badge">${esc(t('no_level'))}</span>`}</div><div style="margin-top:6px">🏆 ${esc(t('rank'))}: <b>${r.rank}</b> / ${r.participants}</div></div></div></div>
    <div class="card"><div class="kv"><span>${esc(t('correct'))}</span><b>${r.correct} / ${r.total_questions}</b></div>
      <div class="kv"><span>${esc(t('score'))}</span><b>${r.score} / ${r.max_score}</b></div>
      <div class="kv"><span>⏱ ${esc(t('time_spent'))}</span><b>${fmtDur(r.time_sec)}</b></div>
      ${r.level ? `<div class="kv"><span>${esc(t('issued'))}</span><b>${r.issued}</b></div><div class="kv"><span>${esc(t('expires'))}</span><b>${r.expires}</b></div>` : ''}</div>
    <div class="card hero"><div class="muted">💡 ${esc(t('mot'))}</div><div style="font-weight:600;margin-top:4px">${esc(r.motivation)}</div></div>
    ${r.has_cert ? `<button class="btn" id="vc" style="margin-bottom:10px">${esc(t('view_cert'))}</button>` : ''}
    <div class="card">${r.details.map(detailRow).join('')}</div><button class="btn ghost" id="cl2">${esc(t('close'))}</button>`;
    $('#cl').onclick = $('#cl2').onclick = closeSheet;
    const vc = $('#vc'); if (vc) vc.onclick = () => { closeSheet(); go('certs'); };
  } catch (e) { sh.innerHTML = `<div class="empty">${esc(t('pending'))}</div><button class="btn ghost" onclick="closeSheet()">${esc(t('close'))}</button>`; }
}

/* ---------------- Sertifikatlarim ---------------- */
async function vCerts() {
  const list = await api('/api/certificates');
  app.innerHTML = header() + `<h2>🎓 ${esc(t('certs_title'))}</h2>` + (list.length ? list.map(c => `
    <div class="card"><div class="between"><div><b>${esc(t('test_code'))}: ${esc(c.code)}</b><div class="muted">${c.issued} → ${c.expires}</div></div><div>${levelBadge(c.level)} <b>${c.percent}%</b></div></div>
    <img class="certimg" data-cimg="${c.id}" style="margin:10px 0" alt="">
    <button class="btn" data-dl="${c.id}" data-code="${esc(c.code)}">⬇️ ${esc(t('download'))}</button></div>`).join('') : `<div class="empty"><i>🎓</i>${esc(t('no_certs'))}</div>`);
  bindHeader();
  document.querySelectorAll('[data-cimg]').forEach(async im => { try { im.src = await blobUrl(`/api/certificates/${im.dataset.cimg}/image`); } catch (e) {} });
  document.querySelectorAll('[data-dl]').forEach(b => b.onclick = async () => {
    try {
      if (tg && TOKEN && tg.openLink) tg.openLink(`${location.origin}/api/certificates/${b.dataset.dl}/image?download=1&t=${encodeURIComponent(TOKEN)}`);
      else await downloadBlob(`/api/certificates/${b.dataset.dl}/image?download=1`, `sertifikat_${b.dataset.code}.png`);
    } catch (e) { toast(t('err')); }
  });
//  document.querySelectorAll('[data-dl]').forEach(b => b.onclick = async () => {
//    try {
//      await api(/api/certificates/${b.dataset.dl}/send, { method: 'POST' });
//      toast(t('saved_ok'));
//    } catch (e) { toast(t('err')); }
//  });
}

/* ---------------- Profil ---------------- */
async function vProf() {
  const r = await api('/api/me'); S.me = r.user; const u = S.me;
  const f = (k, key, type = 'text') => `<label>${esc(t(k))}</label><input id="f_${key}" type="${type}" value="${esc(u[key] ?? '')}">`;
  const ro = (k, v) => `<label>${esc(t(k))}</label><input value="${esc(v ?? '')}" disabled>`;
  const dark = document.documentElement.getAttribute('data-theme') === 'dark';
  app.innerHTML = header() + `<div class="card profile-head">${avatar(u)}<h2 style="margin:4px 0">${esc(fullName(u))}</h2><div class="muted">${u.username ? '@' + esc(u.username) : ''}</div>
    <input type="file" id="photo" accept="image/*" hidden><button class="btn ghost sm" id="photoBtn" style="margin-top:10px">${esc(t('photo'))}</button></div>
  <div class="card"><h3>👤 ${esc(t('prof_title'))}</h3>${f('first_name', 'first_name')}${f('last_name', 'last_name')}${f('age', 'age', 'number')}${f('republic', 'republic')}${f('region', 'region')}${f('district', 'district')}
    ${ro('phone', u.phone)}${ro('chat_id', u.chat_id)}${ro('username', u.username ? '@' + u.username : '—')}<div class="muted" style="margin-top:4px">ℹ️ ${esc(t('username_note'))}</div>
    <button class="btn" id="save" style="margin-top:14px">${esc(t('save_changes'))}</button></div>
  <div class="card"><h3>🌐 ${esc(t('language'))}</h3><div class="seg" style="margin:0">${[['uz', "🇺🇿 O'zbekcha"], ['ru', '🇷🇺 Русский'], ['en', '🇬🇧 English']].map(([c, n]) => `<button data-lang="${c}" class="${u.lang === c ? 'on' : ''}">${n}</button>`).join('')}</div>
    <h3 style="margin-top:14px">🎨 ${esc(t('theme'))}</h3><div class="seg" style="margin:0"><button data-th="light" class="${!dark ? 'on' : ''}">${esc(t('light'))}</button><button data-th="dark" class="${dark ? 'on' : ''}">${esc(t('dark'))}</button></div></div>`;
  bindHeader();
  $('#photoBtn').onclick = () => $('#photo').click();
  $('#photo').onchange = async e => {
    const file = e.target.files[0]; if (!file) return; const fd = new FormData(); fd.append('file', file);
    try { const r = await api('/api/me/selfie', { method: 'POST', form: fd }); S.me = r.user; toast(t('saved_ok')); vProf(); } catch (er) { toast(t('err')); }
  };
  $('#save').onclick = async () => {
    const body = {}; ['first_name', 'last_name', 'republic', 'region', 'district'].forEach(k => body[k] = $('#f_' + k).value);
    body.age = parseInt($('#f_age').value) || null;
    try { const r = await api('/api/me', { method: 'PUT', json: body }); S.me = r.user; toast(t('saved_ok')); vProf(); } catch (e) { toast(t('err')); }
  };
  document.querySelectorAll('[data-lang]').forEach(b => b.onclick = async () => {
    try { const r = await api('/api/me', { method: 'PUT', json: { lang: b.dataset.lang } }); S.me = r.user; LANG = r.user.lang; renderTabbar(); vProf(); } catch (e) { toast(t('err')); }
  });
  document.querySelectorAll('[data-th]').forEach(b => b.onclick = () => { applyTheme(b.dataset.th); vProf(); });
}

/* ---------------- Boshlash ---------------- */
(async function boot() {
  try {
    const r = await api('/api/me'); S.me = r.user; LANG = r.user.lang || 'uz';
  } catch (e) {
    app.innerHTML = `<div class="empty"><i>🔒</i>${esc(t('no_tg'))}</div>`; return;
  }
  document.documentElement.lang = LANG;
  if (!S.me.registered) { app.innerHTML = header() + `<div class="empty"><i>📝</i>${esc(t('reg_needed'))}</div>`; bindHeader(); return; }
  let tab = QS.get('tab') || 'dash';
  if (S.prefill) tab = 'nat';
  if (tab === 'results') tab = 'res';
  go(TABS.some(x => x[0] === tab) ? tab : 'dash');
})();
