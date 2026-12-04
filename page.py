"""quizsprint.shop का पूरा डिज़ाइन (HTML + CSS + JavaScript) इसी फ़ाइल में है।
डिज़ाइन बदलना हो तो नीचे HTML के अंदर बदलें।"""

HTML = r"""<!DOCTYPE html>
<html lang="hi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>quizsprint.shop</title>
<style>
:root { box-sizing: border-box; padding-top: env(safe-area-inset-top, 0px); padding-bottom: env(safe-area-inset-bottom, 0px); }
*, *::before, *::after { box-sizing: border-box; }
html, body { margin: 0; min-height: 100%; }
body { background: #0a0c0a; color: #f2f5f2; font-family: system-ui, -apple-system, "Noto Sans Devanagari", sans-serif; }
button { font-family: inherit; }

.page { display: none; min-height: 100vh; }
.page.active { display: block; }
#chat.active { display: flex; flex-direction: column; height: 100vh; }

.nav { display: flex; justify-content: space-between; align-items: center; padding: 16px 20px; border-bottom: 1px solid #1c211c; }
.logo { font-weight: 800; font-size: 18px; }
.logo span { color: #4ade80; }
.pill { font-size: 12px; padding: 6px 12px; border: 1px solid #2a332a; border-radius: 999px; color: #9fb19f; background: #0f130f; }

.hero { padding: 48px 20px 32px; text-align: center; max-width: 720px; margin: 0 auto; }
.eyebrow { display: inline-block; font-size: 12px; letter-spacing: 1px; text-transform: uppercase; color: #4ade80; border: 1px solid #1f3a26; background: #0d1a10; padding: 6px 12px; border-radius: 999px; margin-bottom: 22px; }
h1 { font-size: clamp(40px, 9vw, 72px); line-height: 1.05; margin: 0 0 18px; letter-spacing: -1px; }
h1 em { font-style: normal; color: #4ade80; display: block; }
.sub { font-size: 17px; color: #9fb19f; line-height: 1.6; margin: 0 auto 28px; max-width: 520px; }
.checks { margin-top: 18px; font-size: 13px; color: #6f806f; }
.checks span { margin: 0 8px; }
.credit-card { margin: 36px auto 0; max-width: 360px; padding: 14px 16px; border-radius: 12px; background: #0f150f; border: 1px solid #1f3a26; display: flex; justify-content: space-between; align-items: center; font-size: 14px; }
.credit-card b { color: #4ade80; }

.btn { font-size: 16px; font-weight: 600; padding: 14px 26px; border-radius: 10px; border: 1px solid #2a332a; background: #111611; color: #f2f5f2; cursor: pointer; }
.btn.primary { background: #f2f5f2; color: #0a0c0a; border-color: #f2f5f2; }
.btn.full { width: 100%; padding: 15px; }
.btn:active { transform: scale(0.98); }
.btns { display: flex; gap: 12px; justify-content: center; flex-wrap: wrap; }
.stack { display: flex; flex-direction: column; gap: 12px; max-width: 420px; margin: 0 auto; }

.wrap { max-width: 720px; margin: 0 auto; padding: 28px 20px 40px; }
.center { text-align: center; }
.back { background: none; border: none; color: #9fb19f; font-size: 14px; cursor: pointer; padding: 0; margin-bottom: 18px; }
h2 { font-size: 28px; margin: 0 0 6px; }
.lead { color: #9fb19f; margin: 0 0 22px; line-height: 1.5; }
.fine { text-align: center; font-size: 13px; color: #6f806f; margin-top: 22px; }

.field { max-width: 420px; margin: 0 auto 14px; text-align: left; }
.field label { display: block; font-size: 13px; color: #9fb19f; margin-bottom: 6px; }
.field input { width: 100%; padding: 14px; font-size: 16px; background: #0f130f; border: 1px solid #2a332a; border-radius: 10px; color: #f2f5f2; }

.grid { display: grid; gap: 14px; }
.card { position: relative; background: #0f130f; border: 1px solid #1c211c; border-radius: 16px; padding: 20px; cursor: pointer; }
.card:hover, .card.sel { border-color: #4ade80; }
.icon { width: 42px; height: 42px; border-radius: 10px; display: grid; place-items: center; font-weight: 800; margin-bottom: 14px; color: #0a0c0a; }
.label { font-size: 12px; color: #6f806f; text-transform: uppercase; letter-spacing: 1px; }
.card h3 { margin: 4px 0 6px; font-size: 22px; }
.company { font-size: 14px; color: #9fb19f; }
.cost { display: inline-block; margin-top: 12px; font-size: 13px; font-weight: 600; color: #f2f5f2; border: 1px solid #2a332a; padding: 6px 12px; border-radius: 999px; }
.free { display: inline-block; margin-top: 12px; font-size: 13px; font-weight: 600; color: #0a0c0a; background: #4ade80; padding: 6px 12px; border-radius: 999px; }
.bar { margin-top: 26px; display: flex; justify-content: space-between; align-items: center; gap: 12px; padding: 14px 16px; border-radius: 12px; background: #0f150f; border: 1px solid #1f3a26; flex-wrap: wrap; }
.refbox { margin-top: 18px; font-size: 13px; color: #9fb19f; display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }
.refbox input { flex: 1; min-width: 180px; padding: 8px; font-size: 13px; background: #0f130f; border: 1px solid #2a332a; border-radius: 8px; color: #f2f5f2; }
.refbox button { padding: 8px 12px; font-size: 13px; border-radius: 8px; border: 1px solid #2a332a; background: #111611; color: #f2f5f2; cursor: pointer; }

/* chat */
.topbar { display: flex; align-items: center; gap: 10px; padding: 12px 14px; border-bottom: 1px solid #1c211c; }
.topbar .title { flex: 1; font-size: 15px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.icon-btn { background: #111611; border: 1px solid #2a332a; color: #f2f5f2; width: 38px; height: 38px; border-radius: 10px; padding: 0; font-size: 16px; cursor: pointer; }
.cr { font-size: 13px; color: #4ade80; font-weight: 600; white-space: nowrap; }
.shell { flex: 1; display: flex; min-height: 0; position: relative; }
#side { position: absolute; top: 0; bottom: 0; left: 0; width: 270px; background: #0f130f; border-right: 1px solid #1c211c; padding: 16px; transform: translateX(-100%); transition: transform .2s; z-index: 5; overflow-y: auto; }
#side.open { transform: none; }
.side-head { font-size: 12px; color: #6f806f; text-transform: uppercase; letter-spacing: 1px; margin: 4px 0 8px; }
.side-item { display: block; background: none; border: none; color: #f2f5f2; text-align: left; padding: 10px; border-radius: 8px; font-size: 14px; cursor: pointer; width: 100%; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.side-item.on, .side-item:hover { background: #1a211a; }
.main { flex: 1; display: flex; flex-direction: column; min-width: 0; }
#msgs { flex: 1; overflow-y: auto; padding: 14px; }
.msg { max-width: 85%; padding: 11px 14px; margin: 8px 0; border-radius: 14px; white-space: pre-wrap; line-height: 1.5; font-size: 15px; }
.msg.user { background: #f2f5f2; color: #0a0c0a; margin-left: auto; border-bottom-right-radius: 4px; }
.msg.bot { background: #0f130f; border: 1px solid #1c211c; border-bottom-left-radius: 4px; }
.msg.err { border-color: #7f1d1d; color: #fca5a5; }
.chatad { margin: 6px 0; padding: 10px; text-align: center; font-size: 12px; color: #6f806f; border: 1px dashed #2a332a; border-radius: 10px; }
.composer { padding: 10px 12px calc(10px + env(safe-area-inset-bottom, 0px)); border-top: 1px solid #1c211c; }
.pill-btn { background: #111611; border: 1px solid #2a332a; color: #9fb19f; font-size: 12px; padding: 6px 12px; border-radius: 999px; margin-bottom: 8px; cursor: pointer; }
.row { display: flex; gap: 8px; }
#chatIn { flex: 1; padding: 12px; font-size: 16px; background: #0f130f; border: 1px solid #2a332a; border-radius: 12px; color: #f2f5f2; min-width: 0; }
#sendBtn { background: #f2f5f2; color: #0a0c0a; border: none; border-radius: 12px; width: 48px; font-size: 20px; cursor: pointer; }
#sendBtn:disabled { opacity: .5; }

@media (min-width: 760px) {
  #side { position: static; transform: none; width: 250px; }
  .icon-btn.menu { display: none; }
}
</style>
</head>
<body>

<!-- पेज 1: शुरुआत -->
<section class="page active" id="page1">
  <div class="nav">
    <div class="logo">quiz<span>sprint</span>.shop</div>
    <div class="pill" id="creditPill1">500 क्रेडिट</div>
  </div>
  <div class="hero">
    <div class="eyebrow">The multi-model AI workspace</div>
    <h1>One chat.<em>More minds.</em></h1>
    <p class="sub">एक ही जगह से ChatGPT और DeepSeek से बात करें।</p>
    <div class="btns">
      <button class="btn primary" id="startBtn">Start</button>
      <button class="btn" id="exploreBtn">Explore models ↓</button>
    </div>
    <div class="checks"><span>✓ पासवर्ड या OTP नहीं</span><span>✓ 500 क्रेडिट से शुरू</span></div>
    <div class="credit-card"><span>रेफर करें और क्रेडिट पाएँ</span><b>+100 credits</b></div>
  </div>
</section>

<!-- पेज 2: लॉगिन विकल्प -->
<section class="page" id="login">
  <div class="nav">
    <div class="logo">quiz<span>sprint</span>.shop</div>
    <div class="pill">500 मुफ़्त क्रेडिट</div>
  </div>
  <div class="wrap center">
    <h2>अपना अकाउंट बनाएँ</h2>
    <p class="lead">आगे बढ़ने के लिए कोई एक तरीका चुनें।</p>
    <div class="stack">
      <button class="btn full" id="appleBtn">Continue with Apple</button>
      <button class="btn full" id="emailBtn">Continue with Email</button>
      <button class="btn full" id="googleBtn">Continue with Google</button>
    </div>
    <p class="fine">साइन अप करने पर 500 मुफ़्त क्रेडिट मिलेंगे</p>
  </div>
</section>

<!-- पेज 3: साइन अप -->
<section class="page" id="signup">
  <div class="nav">
    <div class="logo">quiz<span>sprint</span>.shop</div>
    <div class="pill">500 मुफ़्त क्रेडिट</div>
  </div>
  <div class="wrap center">
    <button class="back" id="signupBack" style="display:block;text-align:left;margin:0 auto 18px;max-width:420px;">← वापस</button>
    <h2 id="signupTitle">ईमेल से साइन अप</h2>
    <p class="lead">अपना ईमेल डालें और अकाउंट बनाएँ।</p>
    <form class="field" onsubmit="return false;">
      <label for="emailInput">ईमेल</label>
      <input id="emailInput" type="email" placeholder="you@example.com" autocomplete="email">
    </form>
    <div class="stack"><button class="btn primary full" id="signupBtn">Sign up</button></div>
  </div>
</section>

<!-- पेज 4: मॉडल चुनें -->
<section class="page" id="page2">
  <div class="nav">
    <div class="logo">quiz<span>sprint</span>.shop</div>
    <div class="pill" id="creditPill">— क्रेडिट</div>
  </div>
  <div class="wrap">
    <button class="back" id="backBtn">← वापस</button>
    <h2>Meet your models.</h2>
    <p class="lead">अलग-अलग सवालों के लिए अलग AI अच्छा होता है। चुनें कि किससे बात करनी है।</p>
    <div class="grid" id="models"></div>
    <div class="bar">
      <span id="selText">कोई मॉडल नहीं चुना गया</span>
      <button class="btn primary" id="openBtn">Open workspace →</button>
    </div>
    <div class="refbox">
      <span>रेफर लिंक (+100 क्रेडिट):</span>
      <input id="reflink" readonly>
      <button id="copyBtn">कॉपी</button>
    </div>
  </div>
</section>

<!-- पेज 5: चैट -->
<section class="page" id="chat">
  <div class="topbar">
    <button class="icon-btn menu" id="menuBtn">☰</button>
    <div class="title" id="chatTitle">नई चैट</div>
    <span class="cr" id="chatCredits">— क्रेडिट</span>
    <button class="icon-btn" id="newBtn">+</button>
  </div>
  <div class="shell">
    <aside id="side">
      <div class="side-head">हाल की चैट</div>
      <div id="recents"></div>
    </aside>
    <div class="main">
      <div id="msgs"></div>
      <div class="composer">
        <button class="pill-btn" id="modelPill">मॉडल ▾</button>
        <div class="row">
          <input id="chatIn" placeholder="कुछ भी पूछें..." autocomplete="off">
          <button id="sendBtn">↑</button>
        </div>
      </div>
    </div>
  </div>
</section>

<script>
const $ = (id) => document.getElementById(id);
const COLORS = ['#74e0b4', '#a78bfa', '#f59e6b', '#60a5fa', '#f472b6', '#facc15'];
const state = { userId: null, code: '', credits: 0, models: [], selected: null, chats: [], current: null };

function show(id) {
  document.querySelectorAll('.page').forEach(p => p.classList.toggle('active', p.id === id));
  window.scrollTo(0, 0);
}

async function api(path, body) {
  const r = await fetch(path, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body)
  });
  const d = await r.json().catch(() => ({}));
  if (!r.ok) throw Object.assign(new Error(d.error || 'कुछ गड़बड़ हुई'), { status: r.status });
  return d;
}

function fmt(n) { return Number.isInteger(n) ? String(n) : n.toFixed(1); }

function updateCredits() {
  const txt = fmt(state.credits) + ' क्रेडिट';
  $('creditPill').textContent = txt;
  $('creditPill1').textContent = txt;
  if (state.current) {
    $('chatCredits').textContent = txt;
  }
}

async function boot() {
  let saved = null;
  try { saved = localStorage.getItem('quizsprintUserId'); } catch (e) {}
  const ref = new URLSearchParams(location.search).get('ref');
  try {
    const d = await api('/api/init', { userId: saved, ref });
    state.userId = d.userId;
    state.code = d.code;
    state.credits = d.credits;
    state.models = d.models;
    try { localStorage.setItem('quizsprintUserId', d.userId); } catch (e) {}
    $('reflink').value = location.origin + '/?ref=' + d.code;
    renderModels();
    updateCredits();
  } catch (e) {
    $('selText').textContent = 'सर्वर से जुड़ नहीं पाए: ' + e.message;
  }
}

function renderModels() {
  const grid = $('models');
  grid.innerHTML = '';
  state.models.forEach((m, i) => {
    const c = document.createElement('div');
    c.className = 'card' + (state.selected && state.selected.key === m.key ? ' sel' : '');
    c.innerHTML = `
      <div class="icon" style="background:${COLORS[i % COLORS.length]}">${m.name.charAt(0)}</div>
      <div class="label">मॉडल</div>
      <h3>${m.name}</h3>
      <div class="company">${m.provider}</div>
      ${m.reward > 0 ? '<div class="free">हर चैट पर +' + fmt(m.reward) + ' क्रेडिट कमाएँ</div>' : ''}
      ${m.cost > 0 ? '<div class="cost">हर चैट पर ' + fmt(m.cost) + ' क्रेडिट खर्च</div>' : ''}`;
    c.onclick = () => {
      state.selected = m;
      $('selText').textContent = m.name + ' चुना गया';
      renderModels();
    };
    grid.appendChild(c);
  });
}

/* ---- स्टार्ट, लॉगिन, साइन अप ---- */
$('startBtn').onclick = () => show('login');
$('exploreBtn').onclick = () => show('page2');
$('backBtn').onclick = () => show('login');
$('appleBtn').onclick = () => { $('signupTitle').textContent = 'Apple से साइन अप'; show('signup'); };
$('googleBtn').onclick = () => { $('signupTitle').textContent = 'Google से साइन अप'; show('signup'); };
$('emailBtn').onclick = () => { $('signupTitle').textContent = 'ईमेल से साइन अप'; show('signup'); };
$('signupBack').onclick = () => show('login');
$('signupBtn').onclick = () => {
  const v = $('emailInput').value.trim();
  if (!v.includes('@')) { $('emailInput').placeholder = 'सही ईमेल डालें'; return; }
  try { localStorage.setItem('quizsprintEmail', v); } catch (e) {}
  show('page2');
};

$('copyBtn').onclick = () => navigator.clipboard && navigator.clipboard.writeText($('reflink').value);

/* ---- चैट ---- */
$('openBtn').onclick = () => {
  if (!state.selected) { $('selText').textContent = 'पहले एक मॉडल चुनें'; return; }
  newChat();
};

function newChat() {
  const m = state.selected || state.models[0];
  if (!m) { alert('मॉडल लोड नहीं हुए, पेज रीलोड करें'); return; }
  const c = { title: 'नई चैट', modelKey: m.key, modelName: m.name, cost: m.cost, reward: m.reward, msgs: [] };
  state.chats.unshift(c);
  openChat(c);
}

function openChat(c) {
  state.current = c;
  show('chat');
  renderChat();
  $('side').classList.remove('open');
}

function renderChat() {
  const c = state.current;
  $('chatTitle').textContent = c.title;
  $('modelPill').textContent = c.modelName + ' ▾';
  updateCredits();

  const box = $('msgs');
  box.innerHTML = '';
  c.msgs.forEach(m => {
    const d = document.createElement('div');
    d.className = 'msg ' + (m.role === 'user' ? 'user' : 'bot') + (m.error ? ' err' : '');
    d.textContent = m.text;
    box.appendChild(d);
    if (m.role === 'user') {
      const ad = document.createElement('div');
      ad.className = 'chatad';
      ad.textContent = 'विज्ञापन (Ad) यहाँ दिखेगा';
      box.appendChild(ad);
    }
  });
  box.scrollTop = box.scrollHeight;

  const rec = $('recents');
  rec.innerHTML = '';
  state.chats.forEach(ch => {
    const b = document.createElement('button');
    b.className = 'side-item' + (ch === c ? ' on' : '');
    b.textContent = ch.title;
    b.onclick = () => openChat(ch);
    rec.appendChild(b);
  });
}

async function sendChat() {
  const c = state.current;
  const text = $('chatIn').value.trim();
  if (!text || !c) return;

  if (c.cost > state.credits) {
    c.msgs.push({ role: 'bot', text: 'क्रेडिट कम हैं! DeepSeek से चैट करके या रेफर करके और कमाएँ।', error: true });
    renderChat();
    return;
  }

  $('chatIn').value = '';
  $('sendBtn').disabled = true;
  if (c.msgs.length === 0) c.title = text.slice(0, 28);

  c.msgs.push({ role: 'user', text });
  const messages = c.msgs.filter(m => !m.error && !m.pending).map(m => ({ role: m.role === 'user' ? 'user' : 'assistant', content: m.text }));
  const pending = { role: 'bot', text: '…', pending: true };
  c.msgs.push(pending);
  renderChat();

  try {
    const d = await api('/api/chat', { userId: state.userId, model: c.modelKey, messages });
    pending.text = d.reply;
    pending.pending = false;
    if (typeof d.credits === 'number') state.credits = d.credits;
  } catch (e) {
    pending.text = 'गलती: ' + e.message;
    pending.pending = false;
    pending.error = true;
  } finally {
    $('sendBtn').disabled = false;
    renderChat();
  }
}

$('menuBtn').onclick = () => $('side').classList.toggle('open');
$('newBtn').onclick = () => newChat();
$('sendBtn').onclick = sendChat;
$('chatIn').onkeydown = (e) => { if (e.key === 'Enter') sendChat(); };
$('modelPill').onclick = () => show('page2');

boot();
</script>
</body>
</html>
"""
