const Charts = (() => {
  const inst = {};
  const css = v => getComputedStyle(document.documentElement).getPropertyValue(v).trim();
  function draw(id, cfg) {
    if (inst[id]) inst[id].destroy();
    const c = css('--muted'), g = css('--border');
    cfg.options = Object.assign({responsive: true, maintainAspectRatio: false}, cfg.options || {});
    cfg.options.plugins = Object.assign({legend: {labels: {color: c}}}, cfg.options.plugins || {});
    cfg.options.scales = cfg.options.scales || {};
    for (const a of ['x', 'y']) {
      cfg.options.scales[a] = Object.assign({ticks: {color: c}, grid: {color: g}}, cfg.options.scales[a] || {});
    }
    inst[id] = new Chart(document.getElementById(id), cfg);
    inst[id]._cfgSrc = cfg;
  }
  const n = v => (v === null || v === undefined ? 0 : Math.round(v));
  function distances(res, rwy) {
    draw('distChart', {type: 'bar', data: {labels: ['Takeoff roll', 'Takeoff w/ factor', 'Landing', 'Landing w/ factor'],
      datasets: [{label: 'Distance (m)', backgroundColor: [css('--accent'), css('--accent'), css('--accent2'), css('--accent2')],
        data: [n(res.takeoff_roll_m), n(res.takeoff_required_m), n(res.landing_dist_m), n(res.landing_required_m)]},
        {type: 'line', label: 'Runway length', data: Array(4).fill(rwy), borderColor: css('--bad'), borderDash: [6, 4], pointRadius: 0}]},
      options: {scales: {y: {title: {display: true, text: 'metres', color: css('--muted')}, beginAtZero: true}}}});
  }
  function sensitivity(rows) {
    draw('sensChart', {type: 'bar', data: {labels: rows.map(r => r.label),
      datasets: [{label: 'Low step: Δ roll (m)', data: rows.map(r => n(r.low_takeoff_roll_m_delta)), backgroundColor: css('--accent2')},
                 {label: 'High step: Δ roll (m)', data: rows.map(r => n(r.high_takeoff_roll_m_delta)), backgroundColor: css('--accent')}]},
      options: {indexAxis: 'y'}});
  }
  function compare(list) {
    const ok = list.filter(s => s.ok);
    draw('cmpChart', {type: 'bar', data: {labels: ok.map(s => s.name),
      datasets: [{label: 'Takeoff roll (m)', data: ok.map(s => n(s.results.takeoff_roll_m)), backgroundColor: css('--accent')},
                 {label: 'Landing distance (m)', data: ok.map(s => n(s.results.landing_dist_m)), backgroundColor: css('--accent2')}]}});
  }
  function refresh() { Object.values(inst).forEach(c => { const s = c._cfgSrc; if (s) { /* redraw with new theme */ } }); }
  return {distances, sensitivity, compare, refresh};
})();
