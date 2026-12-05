const $ = s => document.querySelector(s);
const state = {fields: {}, last: null, sens: null, scenarios: [], cmp: null};
const fmt = (v, u = 'm') => v === null || v === undefined ? 'n/a' : `${Math.round(v).toLocaleString()} ${u}`;

async function api(path, body) {
  try {
    const r = await fetch(path, body ? {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(body)} : {});
    return await r.json();
  } catch { return {ok: false, error: 'Cannot reach the server.'}; }
}
function alertBox(msg, type = 'danger') {
  $('#alerts').innerHTML = `<div class="alert alert-${type} alert-dismissible">${msg}<button class="btn-close" data-bs-dismiss="alert"></button></div>`;
  if (type === 'success') setTimeout(() => $('#alerts').innerHTML = '', 2500);
}
function busy(btn, on) { btn.disabled = on; btn.dataset.t = btn.dataset.t || btn.innerHTML; btn.innerHTML = on ? '<span class="spinner-border spinner-border-sm"></span> Working…' : btn.dataset.t; }

/* Theme */
function setTheme(t) {
  document.documentElement.dataset.theme = t; localStorage.setItem('theme', t);
  $('#themeBtn').innerHTML = `<i class="bi bi-${t === 'dark' ? 'sun' : 'moon-stars'}"></i>`;
  if (state.last) renderAll();
}
$('#themeBtn').onclick = () => setTheme(document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark');

/* Form */
function buildForm() {
  $('#simForm').innerHTML = Object.entries(state.fields).map(([k, f]) => `
    <div class="col-6 col-md-4 col-lg-3"><label class="form-label" for="${k}">${f.label}${f.unit ? ' (' + f.unit + ')' : ''}</label>
    <input class="form-control" id="${k}" name="${k}" type="number" step="any" min="${f.min}" max="${f.max}" value="${f.default}" title="Allowed: ${f.min} to ${f.max}">
    <div class="fb" id="fb_${k}"></div></div>`).join('');
}
const readParams = () => Object.fromEntries(Object.keys(state.fields).map(k => [k, $('#' + k).value === '' ? null : Number($('#' + k).value)]));
function showErrors(errs) {
  document.querySelectorAll('.fb').forEach(e => e.textContent = '');
  document.querySelectorAll('.is-invalid').forEach(e => e.classList.remove('is-invalid'));
  Object.entries(errs || {}).forEach(([k, m]) => { $('#' + k).classList.add('is-invalid'); $('#fb_' + k).textContent = m; });
}

/* Simulation */
async function run() {
  const btn = $('#runBtn'); busy(btn, true);
  const res = await api('/api/simulate', {params: readParams()});
  busy(btn, false);
  if (!res.ok) { showErrors(res.errors); return alertBox(res.error || 'Please fix the highlighted inputs.'); }
  showErrors({}); state.last = res; state.sens = null; renderAll(); $('#saveScn').disabled = false;
  alertBox('Simulation complete.', 'success');
}
function renderAll() {
  const r = state.last.results, i = state.last.inputs;
  const good = r.status.startsWith('Within');
  $('#status').className = 'badge-soft ' + (good ? 'good' : 'bad'); $('#status').textContent = r.status;
  const k = [['Takeoff ground roll', fmt(r.takeoff_roll_m)], ['Landing distance', fmt(r.landing_dist_m)],
    ['Takeoff margin', fmt(r.takeoff_margin_m)], ['Landing margin', fmt(r.landing_margin_m)],
    ['Stall speed', r.stall_speed_ms.toFixed(1) + ' m/s'], ['Liftoff speed', r.liftoff_speed_ms.toFixed(1) + ' m/s'],
    ['Air density', r.air_density.toFixed(3) + ' kg/m³'], ['Density ratio', r.density_ratio.toFixed(3)]];
  $('#kpis').innerHTML = k.map(([l, v]) => `<div class="col-6 col-lg-3"><div class="card-x kpi"><div class="l">${l}</div><div class="v">${v}</div></div></div>`).join('');
  $('#resTable').innerHTML = '<tbody>' + [['Required takeoff (with factor)', fmt(r.takeoff_required_m)], ['Required landing (with factor)', fmt(r.landing_required_m)],
    ['Runway length', fmt(i.runway_length_m)], ['Touchdown speed', r.touchdown_speed_ms.toFixed(1) + ' m/s'], ['Safety factor', i.safety_factor]]
    .map(([a, b]) => `<tr><td>${a}</td><td class="text-end fw-semibold">${b}</td></tr>`).join('') + '</tbody>';
  $('#assump').innerHTML = state.last.assumptions.map(a => `<li>${a}</li>`).join('');
  Charts.distances(r, i.runway_length_m);
  if (state.sens) renderSens(); if (state.cmp) renderCmp();
}

/* Sensitivity */
async function runSens() {
  const btn = $('#sensBtn'); busy(btn, true);
  const res = await api('/api/sensitivity', {params: readParams()}); busy(btn, false);
  if (!res.ok) { showErrors(res.errors); return alertBox(res.error || 'Fix the inputs first.'); }
  state.sens = res; renderSens();
}
function renderSens() {
  const rows = state.sens.rows; Charts.sensitivity(rows);
  $('#sensTable').innerHTML = '<thead><tr><th>Input</th><th>Low → roll Δ</th><th>High → roll Δ</th><th>Swing</th></tr></thead><tbody>' +
    rows.map(r => `<tr><td>${r.label}</td><td>${r.low_value.toFixed(2)} → ${fmt(r.low_takeoff_roll_m_delta)}</td><td>${r.high_value.toFixed(2)} → ${fmt(r.high_takeoff_roll_m_delta)}</td><td>${fmt(r.takeoff_swing_m)}</td></tr>`).join('') + '</tbody>';
}

/* Scenarios */
function listScn() {
  $('#scnList').textContent = state.scenarios.length ? 'Saved: ' + state.scenarios.map(s => s.name).join(', ') : 'No scenarios saved. Run a simulation, then press “Save as scenario”.';
}
$('#saveScn').onclick = () => {
  if (state.scenarios.length >= 6) return alertBox('Maximum 6 scenarios.', 'warning');
  state.scenarios.push({name: 'Scenario ' + (state.scenarios.length + 1), params: state.last.inputs}); listScn();
  alertBox('Scenario saved.', 'success');
};
$('#clrScn').onclick = () => { state.scenarios = []; state.cmp = null; listScn(); $('#cmpTable').innerHTML = ''; Charts.compare([]); };
$('#cmpBtn').onclick = async () => {
  if (state.scenarios.length < 2) return alertBox('Save at least 2 scenarios to compare.', 'warning');
  const btn = $('#cmpBtn'); busy(btn, true);
  const res = await api('/api/compare', {scenarios: state.scenarios}); busy(btn, false);
  state.cmp = res.scenarios; renderCmp();
};
function renderCmp() {
  Charts.compare(state.cmp);
  $('#cmpTable').innerHTML = '<thead><tr><th>Scenario</th><th>Mass</th><th>Wind</th><th>Alt</th><th>Takeoff roll</th><th>Landing</th><th>Status</th></tr></thead><tbody>' +
    state.cmp.map(s => s.ok ? `<tr><td>${s.name}</td><td>${fmt(s.inputs.mass_kg, 'kg')}</td><td>${s.inputs.headwind_ms} m/s</td><td>${fmt(s.inputs.altitude_m)}</td><td>${fmt(s.results.takeoff_roll_m)}</td><td>${fmt(s.results.landing_dist_m)}</td><td>${s.results.status}</td></tr>` : `<tr><td>${s.name}</td><td colspan=6>Invalid inputs</td></tr>`).join('') + '</tbody>';
}

/* AI insights */
$('#insBtn').onclick = async () => {
  const btn = $('#insBtn'); busy(btn, true);
  const res = await api('/api/insights', {params: readParams()}); busy(btn, false);
  if (!res.ok) { showErrors(res.errors); return alertBox('Fix the inputs first.'); }
  const src = res.source === 'gemini' ? 'Generated by Gemini' : 'Rule-based summary (Gemini unavailable' + (res.note ? ': ' + res.note : '') + ')';
  $('#insText').innerHTML = '';
  const p = document.createElement('div'); p.style.whiteSpace = 'pre-wrap'; p.textContent = res.text;
  const s = document.createElement('div'); s.className = 'small text-muted mt-2'; s.textContent = src;
  $('#insText').append(p, s);
};

/* Chat */
const sugg = ['What is this project about?', 'Explain my results', 'How is it calculated?', 'Who is Umer?', 'Show Umer\'s portfolio', 'What are Umer\'s skills?', 'How can I contact Umer?'];
const history = [];
function linkify(el, text) {
  text.split(/(https?:\/\/[^\s)]+)/g).forEach(part => {
    if (/^https?:\/\//.test(part)) { const a = document.createElement('a'); a.href = part; a.target = '_blank'; a.rel = 'noopener'; a.textContent = part; el.append(a); }
    else el.append(document.createTextNode(part));
  });
}
function addMsg(text, who, note) {
  const d = document.createElement('div'); d.className = 'msg ' + who; linkify(d, text);
  if (note) { const s = document.createElement('small'); s.textContent = note; d.append(s); }
  $('#chatLog').append(d); $('#chatLog').scrollTop = 1e9; return d;
}
function greet() { $('#chatLog').innerHTML = ''; history.length = 0; addMsg('Hi, I am the Runway AI Assistant. Ask me about this project (inputs, formulas, results, sensitivity, limits) or about its creator, Muhammad Umer. Run a simulation first for result-specific answers.', 'ai'); }
async function send(text) {
  if (!text.trim()) return;
  addMsg(text, 'user'); $('#chatInput').value = '';
  const t = addMsg('', 'ai'); t.innerHTML = '<span class="typing"><span></span><span></span><span></span></span>';
  const res = await api('/api/chat', {message: text, params: state.last ? state.last.inputs : null, history: history.slice(-6)});
  t.remove();
  if (!res.ok) return addMsg(res.error || 'Something went wrong.', 'ai');
  history.push({role: 'user', text}, {role: 'ai', text: res.text});
  addMsg(res.text, 'ai', res.source === 'gemini' ? 'Gemini' : 'Rule-based answer (Gemini unavailable)');
}
$('#chatFab').onclick = () => $('#chatPanel').classList.toggle('d-none');
$('#chatClose').onclick = () => $('#chatPanel').classList.add('d-none');
$('#chatClear').onclick = greet;
$('#chatForm').onsubmit = e => { e.preventDefault(); send($('#chatInput').value); };
$('#chatSugg').innerHTML = sugg.map(s => `<button type="button">${s}</button>`).join('');
$('#chatSugg').onclick = e => { if (e.target.tagName === 'BUTTON') send(e.target.textContent); };

/* About the creator */
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
function renderAbout(p) {
  const L = p.links, init = p.name.split(' ').map(w => w[0]).slice(-2).join('');
  $('#aboutCard').innerHTML = `
    <div class="d-flex gap-3 align-items-center mb-3"><div class="avatar">${esc(init)}</div>
      <div><h5 class="m-0">${esc(p.name)}</h5><div class="text-muted">${esc(p.title)}</div>
      <span class="badge-soft good mt-1 d-inline-block">${esc(p.status)}</span></div></div>
    <p>${esc(p.summary)}</p>
    <div class="row g-3 small mb-2"><div class="col-md-6"><b>Location:</b> ${esc(p.location)}</div><div class="col-md-6"><b>Education:</b> ${esc(p.education)}</div></div>
    <p class="small text-muted">${esc(p.also)}</p>
    <div class="sk-title">Currently exploring</div>${p.exploring.map(x => `<span class="chip">${esc(x)}</span>`).join('')}
    <div class="sk-title">Skills</div>${Object.entries(p.skills).map(([g, v]) => `<div class="small"><b>${esc(g)}:</b> ${v.map(x => `<span class="chip">${esc(x)}</span>`).join('')}</div>`).join('')}
    <div class="sk-title">Projects</div><div class="row g-3">${p.projects.map(x => `<div class="col-md-6 col-lg-4"><div class="proj">
      <div class="fw-semibold">${esc(x.name)}${x.featured ? ' <span class="badge-soft">Featured</span>' : ''}</div><div class="small text-muted my-1">${esc(x.desc)}</div>
      <div>${x.tech.map(t => `<span class="chip">${esc(t)}</span>`).join('')}</div>
      <div class="small mt-1"><a href="${esc(x.url)}" target="_blank" rel="noopener">Details</a>${x.demo ? ` · <a href="${esc(x.demo)}" target="_blank" rel="noopener">Live demo</a>` : ''}</div></div></div>`).join('')}</div>
    <div class="sk-title">Services</div><ul class="small">${p.services.map(([a, b]) => `<li><b>${esc(a)}:</b> ${esc(b)}</li>`).join('')}</ul>
    <div class="sk-title">Contact &amp; links</div>
    <div class="d-flex flex-wrap gap-2">
      <a class="btn btn-primary btn-sm" href="${esc(L.Portfolio)}" target="_blank" rel="noopener"><i class="bi bi-globe"></i> Portfolio</a>
      <a class="btn btn-outline-primary btn-sm" href="${esc(L['CV (PDF)'])}" target="_blank" rel="noopener"><i class="bi bi-file-earmark-person"></i> CV</a>
      <a class="btn btn-outline-secondary btn-sm" href="${esc(L.GitHub)}" target="_blank" rel="noopener"><i class="bi bi-github"></i> GitHub</a>
      <a class="btn btn-outline-secondary btn-sm" href="${esc(L.LinkedIn)}" target="_blank" rel="noopener"><i class="bi bi-linkedin"></i> LinkedIn</a>
      <a class="btn btn-outline-secondary btn-sm" href="mailto:${esc(p.email)}"><i class="bi bi-envelope"></i> ${esc(p.email)}</a>
      <a class="btn btn-outline-secondary btn-sm" href="https://wa.me/${esc(p.phone_whatsapp.replace(/\D/g, ''))}" target="_blank" rel="noopener"><i class="bi bi-whatsapp"></i> ${esc(p.phone_whatsapp)}</a>
    </div>`;
}
api('/api/profile').then(p => p.name ? renderAbout(p) : ($('#aboutCard').textContent = 'Profile unavailable.'));

/* Init */
$('#runBtn').onclick = e => { e.preventDefault(); run(); };
$('#resetBtn').onclick = e => { e.preventDefault(); Object.entries(state.fields).forEach(([k, f]) => $('#' + k).value = f.default); showErrors({}); };
$('#sensBtn').onclick = runSens;
(async () => {
  setTheme(localStorage.getItem('theme') || 'light'); greet();
  const d = await api('/api/defaults');
  if (!d.fields) return alertBox('Could not load the simulator settings.');
  state.fields = d.fields; buildForm();
  $('#aiBadge').textContent = d.ai_configured ? 'Gemini: connected' : 'Gemini: no key (fallback mode)';
  run();
})();
