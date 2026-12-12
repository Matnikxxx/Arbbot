/* Arbbot research dashboard. Static: reads persisted results produced by GitHub Actions.
   Data source: window.ARBBOT_DATA (self-contained build) or data/*.json (GitHub Pages). */
"use strict";
const $ = (s, el = document) => el.querySelector(s);
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const pct = (v, d = 1) => v == null || !isFinite(v) ? "n/a" : (v * 100).toFixed(d) + "%";
const num = (v, d = 2) => v == null || !isFinite(v) ? "n/a" : Number(v).toFixed(d);
const PH = ["train", "validation", "test", "forward"];
const PHC = {train: "#4c72b0", validation: "#dd8452", test: "#2f8f4e", forward: "#8172b3"};
let DATA = null; const RUNS = {}; const charts = [];

async function getIndex() {
  if (window.ARBBOT_DATA) return window.ARBBOT_DATA.index;
  const r = await fetch("data/index.json", {cache: "no-store"});
  if (!r.ok) throw new Error("No research results published yet (data/index.json missing).");
  return r.json();
}
async function getRun(id) {
  if (!id) return null;
  if (RUNS[id]) return RUNS[id];
  if (window.ARBBOT_DATA) return (RUNS[id] = window.ARBBOT_DATA.runs[id]);
  const r = await fetch(`data/runs/${id}.json`); return r.ok ? (RUNS[id] = await r.json()) : null;
}
async function getSchema() {
  if (window.ARBBOT_DATA) return window.ARBBOT_DATA.schema;
  return (await fetch("data/schema.json")).json();
}
function clsTag(c) { return c ? `<span class="tag ${esc(String(c).split(" ")[0])}">${esc(c)}</span>` : '<span class="muted">n/a</span>'; }
function killCharts() { while (charts.length) charts.pop().destroy(); }
function down(entries, n = 700) { if (entries.length <= n) return entries; const k = Math.ceil(entries.length / n); return entries.filter((_, i) => i % k === 0 || i === entries.length - 1); }

function lineChart(el, sets, opts = {}) {
  const dates = [...new Set(sets.flatMap(s => Object.keys(s.data || {})))].sort();
  const keep = down(dates.map((d, i) => [d, i])).map(x => x[0]);
  const ds = sets.map(s => ({label: s.label, data: keep.map(d => s.data[d] ?? null), borderColor: s.color, backgroundColor: s.fill || s.color,
    borderDash: s.dash || [], borderWidth: 1.4, pointRadius: s.points || 0, spanGaps: false, fill: s.fillArea ? "origin" : false,
    showLine: s.showLine !== false, pointBackgroundColor: s.pointColors}));
  charts.push(new Chart(el, {type: "line", data: {labels: keep, datasets: ds}, options: {animation: false, maintainAspectRatio: false,
    interaction: {mode: "index", intersect: false}, plugins: {legend: {labels: {boxWidth: 12, font: {size: 11}}}, title: {display: !!opts.title, text: opts.title}},
    scales: {x: {ticks: {maxTicksLimit: 8, font: {size: 10}}}, y: {ticks: {font: {size: 10}, callback: opts.pct ? v => (v * 100).toFixed(0) + "%" : undefined}}}}}));
}
function barChart(el, labels, sets, opts = {}) {
  charts.push(new Chart(el, {type: "bar", data: {labels, datasets: sets.map(s => ({label: s.label, data: s.data, backgroundColor: s.color, type: s.type || "bar", borderColor: s.color, pointRadius: 0}))},
    options: {animation: false, maintainAspectRatio: false, plugins: {legend: {display: sets.length > 1}, title: {display: !!opts.title, text: opts.title}},
      scales: {y: {type: opts.log ? "logarithmic" : "linear", ticks: {font: {size: 10}}}, x: {ticks: {font: {size: 10}, maxRotation: 60}}}}}));
}
function box(title, inner = "", cls = "") { return `<div class="card ${cls}"><h3>${esc(title)}</h3>${inner}</div>`; }
function canvasBox(id, h = 280) { return `<div class="chartbox" style="height:${h}px"><canvas id="${id}"></canvas></div>`; }

/* Sortable, searchable table. cols: [{k, label, f}] */
function table(rows, cols, {id = "t" + Math.random().toString(36).slice(2), search = true, onClick} = {}) {
  setTimeout(() => {
    const host = document.getElementById(id); if (!host) return;
    let sortK = null, asc = false, q = "";
    const render = () => {
      let r = rows.filter(x => !q || JSON.stringify(x).toLowerCase().includes(q));
      if (sortK) r = [...r].sort((a, b) => { const x = a[sortK], y = b[sortK]; return (x > y ? 1 : x < y ? -1 : 0) * (asc ? 1 : -1); });
      host.querySelector("tbody").innerHTML = r.map((x, i) => `<tr data-i="${rows.indexOf(x)}">${cols.map(c => `<td>${c.f ? c.f(x[c.k], x) : esc(x[c.k] ?? "")}</td>`).join("")}</tr>`).join("") ||
        `<tr><td colspan="${cols.length}" class="muted">No rows</td></tr>`;
    };
    host.querySelectorAll("th").forEach((th, j) => th.onclick = () => { const k = cols[j].k; asc = sortK === k ? !asc : false; sortK = k; render(); });
    const inp = host.querySelector("input"); if (inp) inp.oninput = e => { q = e.target.value.toLowerCase(); render(); };
    if (onClick) host.querySelector("tbody").onclick = e => { const tr = e.target.closest("tr"); if (tr && tr.dataset.i) { host.querySelectorAll("tr").forEach(t => t.classList.remove("sel")); tr.classList.add("sel"); onClick(rows[+tr.dataset.i]); } };
    render();
  });
  return `<div id="${id}">${search ? '<div class="row"><input placeholder="Search…" style="min-width:220px"></div>' : ""}<div class="tablewrap"><table><thead><tr>${cols.map(c => `<th>${esc(c.label)}</th>`).join("")}</tr></thead><tbody></tbody></table></div></div>`;
}

function runPicker(strategy, current) {
  const opts = DATA.runs.filter(r => r.strategy === strategy).reverse()
    .map(r => `<option value="${r.run_id}" ${r.run_id === current ? "selected" : ""}>${r.run_id} · ${r.status}${r.classification ? " · " + r.classification : ""}</option>`).join("");
  return `<div class="row"><label class="muted">Run</label><select id="runpick">${opts}</select></div>`;
}
function bindPicker(page) { const s = $("#runpick"); if (s) s.onchange = () => { location.hash = `#${page}/${s.value}`; }; }
function metricsTable(phases, kind = "net") {
  const rows = PH.filter(p => phases[p]).map(p => ({phase: p, ...phases[p][kind].metrics, be: phases[p].break_even_cost_bps}));
  return table(rows, [{k: "phase", label: "Phase", f: v => `<b class="phase-${v}">${v}</b>`}, {k: "start", label: "Start"}, {k: "end", label: "End"},
    {k: "total_return", label: "Total", f: v => pct(v)}, {k: "cagr", label: "CAGR", f: v => pct(v)}, {k: "volatility", label: "Vol", f: v => pct(v)},
    {k: "sharpe", label: "Sharpe", f: (v, r) => `${num(v)} <span class="muted">±${num(r.sharpe_se)}</span>`}, {k: "sortino", label: "Sortino", f: v => num(v)},
    {k: "calmar", label: "Calmar", f: v => num(v)}, {k: "max_drawdown", label: "Max DD", f: v => pct(v)}, {k: "recovery_days", label: "Recovery d", f: v => v ?? "not recovered"},
    {k: "trades", label: "Trades"}, {k: "win_rate", label: "Win", f: v => pct(v)}, {k: "profit_factor", label: "PF", f: v => num(v)},
    {k: "expectancy", label: "Expectancy $", f: v => num(v, 0)}, {k: "avg_holding_days", label: "Hold d", f: v => num(v, 1)},
    {k: "avg_daily_turnover", label: "Turnover/d", f: v => pct(v)}, {k: "avg_gross_exposure", label: "Gross", f: v => pct(v, 0)},
    {k: "net_profit", label: "Net profit $", f: v => num(v, 0)}, {k: "trading_costs", label: "Costs $", f: v => num(v, 0)},
    {k: "borrow_costs", label: "Borrow $", f: v => num(v, 0)}, {k: "be", label: "Break-even bps", f: v => num(v, 1)}], {search: false});
}
function equityCharts(phases, idE, idD) {
  setTimeout(() => {
    const sets = [];
    PH.filter(p => phases[p]).forEach(p => {
      const norm = e => { const k = Object.keys(e); const b = e[k[0]]; return Object.fromEntries(k.map(d => [d, e[d] / b])); };
      sets.push({label: `${p} net`, data: norm(phases[p].net.equity), color: PHC[p]});
      sets.push({label: `${p} gross`, data: norm(phases[p].gross.equity), color: PHC[p], dash: [4, 3]});
    });
    lineChart(document.getElementById(idE), sets, {title: "Equity, growth of 1 per phase (historical backtest, hypothetical)"});
    lineChart(document.getElementById(idD), PH.filter(p => phases[p]).map(p => ({label: `${p} net drawdown`, data: phases[p].net.drawdown, color: PHC[p], fillArea: true, fill: PHC[p] + "44"})), {pct: true, title: "Net drawdown"});
  });
}

/* ---------------- pages ---------------- */
async function pageOverview() {
  const o = DATA.overview, L = DATA.latest;
  const [p, s, c] = await Promise.all([getRun(L.pairs), getRun(L.statarb), getRun(L.comparison)]);
  const k = (l, v) => `<div class="card kpi"><div class="v">${v ?? "n/a"}</div><div class="l">${l}</div></div>`;
  const cls = (r, name) => r && r.summary ? `<p><b>${name}</b> ${clsTag(r.summary.classification.classification)}<br><span class="muted">${esc(r.summary.classification.reasons.join(" "))}</span></p>` : `<p><b>${name}</b> <span class="muted">no completed run</span></p>`;
  const usage = o.api_usage && !o.api_usage.error ? `${o.api_usage.current_usage ?? "?"} / ${o.api_usage.plan_limit ?? "?"} credits (vendor, per minute window)` : "n/a";
  return `<h2>Overview</h2><div class="grid">
    ${k("Total research runs", o.total_runs)}${k("Pairs tested (candidate pair-windows)", o.pairs_tested)}${k("Stat arb models tested", o.statarb_models_tested)}
    ${k("Candidates passing cointegration (latest)", o.candidates_discovered_latest)}${k("Passing all screens (latest)", o.candidates_passing_screening_latest)}
    ${k("Promising strategies", o.promising)}${k("Rejected / not viable", o.rejected)}</div>
    <div class="grid2" style="margin-top:12px">
    ${box("Strategy classifications (latest runs, independent)", cls(p, "Pairs Trading") + cls(s, "Statistical Arbitrage"))}
    ${box("Research status", `<table>${Object.entries(o.status).map(([k2, v]) => `<tr><td>${k2}</td><td>${esc(v ?? "never run")}</td></tr>`).join("")}</table>
      <p class="muted">Last successful update: ${esc(o.last_successful_update ?? "n/a")}<br>Latest run: ${esc(o.latest_run?.run_id ?? "n/a")} (${esc(o.latest_run?.strategy ?? "")})</p>`)}
    ${box("Historical data", `<p>Coverage: ${esc(o.data_coverage ? o.data_coverage.first + " → " + o.data_coverage.last : "n/a")}</p><p>${esc(JSON.stringify(o.data_headline ?? {}))}</p><p>API usage: ${esc(usage)}</p>`)}
    ${box("Comparison", c && c.summary ? table(c.summary.table, [{k: "criterion", label: "Criterion"}, {k: "pairs", label: "Pairs", f: v => num(v, 3)}, {k: "statarb", label: "Stat arb", f: v => num(v, 3)}], {search: false}) + `<p class="muted">${esc(c.summary.note)}</p>` : '<p class="muted">Run the comparison workflow.</p>')}
    </div>`;
}

async function pagePairs(id) {
  id = id || DATA.latest.pairs; const r = await getRun(id);
  if (!r || !r.summary) return `<h2>Pairs Trading</h2>${runPicker("pairs", id)}<div class="empty">No completed Pairs Trading run yet.</div>`;
  const s = r.summary, pt = r.pairs_table || [];
  const funnel = PH.filter(p => s.phases[p]).map(p => { const t = {phase: p}; s.phases[p].funnel.forEach(w => Object.entries(w).forEach(([k, v]) => { if (k !== "formation_end") t[k] = (t[k] || 0) + v; })); t.windows = s.phases[p].funnel.length; return t; });
  const fk = ["windows", "candidate_pairs", "passed_correlation", "tested_coint", "passed_coint", "passed_fdr", "passed_filters", "selected"];
  setTimeout(() => { bindPicker("pairs"); equityCharts(s.phases, "pe", "pd"); }, 0);
  const pick = row => showPair(s, row);
  const html = `<h2>Pairs Trading ${clsTag(s.classification.classification)}</h2>${runPicker("pairs", id)}
  <p class="muted">${esc(s.classification.reasons.join(" "))} · ${s.n_trials} configurations tried · DSR(test) ${num(s.deflated_sharpe_test)} · selected ${esc(JSON.stringify(s.selected_overrides))}</p>
  <p class="muted">${esc(s.survivorship)}</p>
  ${box("Discovery funnel (sum over formation windows, selected configuration)", table(funnel, [{k: "phase", label: "Phase"}, ...fk.map(k => ({k, label: k.replace(/_/g, " ")}))], {search: false}))}
  <div class="grid2">${box("Equity", canvasBox("pe"))}${box("Drawdown", canvasBox("pd", 200))}</div>
  ${box("Performance by phase (net of base costs)", metricsTable(s.phases))}
  ${box("Pair rankings (research quality + robustness + out-of-sample; click a row)", table(pt, [
    {k: "pair", label: "Pair"}, {k: "industry", label: "Industry"}, {k: "rank_score", label: "Score", f: v => num(v, 3)},
    {k: "train_windows_selected", label: "Win sel. train"}, {k: "validation_windows_selected", label: "val"}, {k: "test_windows_selected", label: "test"},
    {k: "test_return_corr", label: "Corr", f: v => num(v)}, {k: "test_median_eg_p", label: "EG p (test)", f: v => num(v, 4)},
    {k: "test_johansen_reject", label: "Johansen", f: v => v == null ? "" : v ? "reject" : "no"}, {k: "test_beta", label: "Hedge β", f: v => num(v, 3)},
    {k: "test_beta_instability", label: "β instab.", f: v => num(v)}, {k: "test_half_life", label: "Half-life", f: v => num(v, 1)},
    {k: "test_trades", label: "Trades"}, {k: "test_win_rate", label: "Win", f: v => pct(v)}, {k: "test_profit_factor", label: "PF", f: v => num(v)},
    {k: "test_avg_holding_days", label: "Hold d", f: v => num(v, 1)}, {k: "test_gross_pnl", label: "Gross $", f: v => num(v, 0)},
    {k: "test_net_pnl", label: "Net $", f: v => num(v, 0)}, {k: "test_sharpe", label: "Sharpe", f: v => num(v)},
    {k: "test_max_drawdown", label: "Max DD", f: v => pct(v)}, {k: "consistent_val_test", label: "Val+test >0", f: v => v ? "yes" : "no"}], {onClick: pick}))}
  <div id="pairdetail"></div>
  ${box("Configurations tried (train/validation only; test never used for selection)", trialsTable(r))}`;
  setTimeout(() => { if (pt.length) pick(pt[0]); }, 50);
  return html;
}
function showPair(s, row) {
  const c0 = s.spread_charts?.[row.pair], c = c0 && c0.dates ? c0 : null; const el = $("#pairdetail"); if (!el) return;
  const fields = Object.entries(row).filter(([k]) => !["pair", "y", "x"].includes(k));
  el.innerHTML = box(`Pair ${row.pair}`, `<div class="grid2"><div>${c ? canvasBox("sp", 220) + canvasBox("zz", 220) : '<p class="muted">Spread chart available for the top-ranked pairs only.</p>'}</div>
    <div class="tablewrap" style="max-height:460px"><table>${fields.map(([k, v]) => `<tr><td>${esc(k)}</td><td>${esc(typeof v === "number" ? num(v, 4) : typeof v === "object" ? JSON.stringify(v) : v)}</td></tr>`).join("")}</table></div></div>
    ${c ? table(c.trades, [{k: "entry_date", label: "Entry"}, {k: "exit_date", label: "Exit"}, {k: "side", label: "Side"}, {k: "exit_reason", label: "Exit reason"}, {k: "pnl", label: "Net P&L $", f: v => num(v, 0)}], {search: false}) : ""}`);
  if (!c) return;
  charts.filter(ch => ["sp", "zz"].includes(ch.canvas.id)).forEach(ch => { ch.destroy(); charts.splice(charts.indexOf(ch), 1); });
  const sp = {}, z = {}, b = {}, ent = {}, ex = {};
  c.dates.forEach((d, i) => { sp[d] = c.spread[i]; z[d] = c.z[i]; b[d] = c.beta[i]; });
  c.trades.forEach(t => { if (z[t.entry_date] != null) ent[t.entry_date] = z[t.entry_date]; if (z[t.exit_date] != null) ex[t.exit_date] = z[t.exit_date]; });
  lineChart($("#sp"), [{label: "log spread (formation hedge)", data: sp, color: "#4c72b0"}], {title: "Spread in traded windows (historical, hypothetical trades)"});
  lineChart($("#zz"), [{label: "z-score", data: z, color: "#555"}, {label: "entries", data: ent, color: "#1f8a4c", points: 4, showLine: false},
    {label: "exits", data: ex, color: "#c2372f", points: 4, showLine: false}, {label: "hedge β", data: b, color: "#dd8452", dash: [2, 2]}], {title: "Z-score with entry/exit markers"});
}
function trialsTable(r) {
  if (!r.trials) return "";
  const rows = r.trials.trials.map((t, i) => ({i, sel: i === r.trials.selected_index ? "selected" : "", ...t.overrides, train: t.train.sharpe, validation: t.validation.sharpe, stability: t.stability_score, vtr: t.validation.trades}));
  const keys = Object.keys(r.trials.trials[0].overrides);
  return table(rows, [{k: "sel", label: ""}, ...keys.map(k => ({k, label: k})), {k: "train", label: "Train Sharpe", f: v => num(v)}, {k: "validation", label: "Val Sharpe", f: v => num(v)},
    {k: "stability", label: "Stability score", f: v => num(v)}, {k: "vtr", label: "Val trades"}], {search: false}) +
    `<p class="muted">Sensitivity (validation Sharpe, other parameters at selected values): ${esc(JSON.stringify(r.trials.sensitivity))}</p>`;
}

async function pageStatArb(id) {
  id = id || DATA.latest.statarb; const r = await getRun(id);
  if (!r || !r.summary) return `<h2>Statistical Arbitrage</h2>${runPicker("statarb", id)}<div class="empty">No completed Statistical Arbitrage run yet.</div>`;
  const s = r.summary, d = s.diagnostics_train || {}, lp = s.last_portfolio || {};
  setTimeout(() => {
    bindPicker("statarb"); equityCharts(s.phases, "se", "sd");
    if (d.eigenvalues) {
      const ev = d.eigenvalues.slice(0, 20);
      barChart($("#eig"), ev.map((_, i) => "PC" + (i + 1)), [{label: "eigenvalue", data: ev, color: "#4c72b0"}, {label: `noise edge ${num(d.mp_edge)}`, data: ev.map(() => d.mp_edge), color: "#c2372f", type: "line"}], {title: "Eigenvalues (training window)"});
      let c = 0; barChart($("#cum"), ev.map((_, i) => "PC" + (i + 1)), [{label: "cumulative explained", data: d.explained.slice(0, 20).map(x => (c += x)), color: "#55a868"}], {title: "Cumulative explained variance"});
      const e = d.residual.hist_edges, h = d.residual.hist_counts, tot = h.reduce((a, b) => a + b, 0), w = e[1] - e[0];
      const mids = h.map((_, i) => ((e[i] + e[i + 1]) / 2).toFixed(1));
      barChart($("#res"), mids, [{label: "residual density", data: h.map(x => x / tot / w || null), color: "#8172b3"}, {label: "normal", data: mids.map(x => Math.exp(-x * x / 2) / Math.sqrt(2 * Math.PI)), color: "#c2372f", type: "line"}], {title: "Standardised residual returns (log scale)", log: true});
      heat($("#corr"), d.corr_matrix_sorted);
    }
    const w = Object.entries(lp.weights || {}).sort((a, b) => Math.abs(b[1]) - Math.abs(a[1])).slice(0, 40);
    if (w.length) barChart($("#wts"), w.map(x => x[0]), [{label: "weight", data: w.map(x => x[1]), color: w.map(x => x[1] > 0 ? "#2f8f4e" : "#c2372f")}], {title: `Target weights ${lp.date} (top 40 by size)`});
    const be = {}; PH.filter(p => s.phases[p]).forEach(p => Object.assign(be, s.phases[p].net.beta_exposure_series || {}));
    lineChart($("#beta"), [{label: "ex-ante market beta exposure (fraction of equity)", data: be, color: "#dd8452"}], {pct: true});
    const sc = Object.entries(lp.s_scores || {}).filter(x => x[1] !== 0).sort((a, b) => b[1] - a[1]);
    if (sc.length) barChart($("#ss"), sc.map(x => x[0]), [{label: "s-score", data: sc.map(x => x[1]), color: "#4c72b0"}], {title: `Residual s-scores ${lp.date}`});
  }, 0);
  const exp = Object.entries(s.experimental || {}).map(([k, v]) => ({variant: k, val: v.validation?.sharpe, test: v.test?.sharpe, err: v.error}));
  return `<h2>Statistical Arbitrage ${clsTag(s.classification.classification)}</h2>${runPicker("statarb", id)}
  <p class="muted">${esc(s.classification.reasons.join(" "))} · universe ${s.universe_size} stocks · ${s.n_trials} configurations · DSR(test) ${num(s.deflated_sharpe_test)} · selected ${esc(JSON.stringify(s.selected_overrides))}</p>
  <p class="muted">${esc(s.survivorship)}</p>
  ${d.n_stocks ? box("Factor diagnostics (training data only)", `<p>${d.n_stocks} stocks, ${d.n_days} days (${d.start} → ${d.end}); mean correlation ${num(d.mean_corr, 3)}; ${d.n_above_edge} eigenvalues above the random-matrix edge; residual excess kurtosis ${num(d.residual.excess_kurtosis)}; |z|>3 share ${pct(d.residual.share_abs_gt3, 2)} (normal 0.27%). [Experimental] clustering ARI vs sectors: hierarchical ${num(d.clustering_experimental.hierarchical_ari_vs_sector)}, k-means ${num(d.clustering_experimental.kmeans_loadings_ari_vs_sector)}.</p>
    <div class="grid2">${canvasBox("eig")}${canvasBox("cum")}${canvasBox("res")}<div><canvas id="corr" width="420" height="420" style="width:100%;max-width:420px"></canvas><div class="muted">Correlation matrix sorted by sector</div></div></div>`) : ""}
  <div class="grid2">${box("Equity", canvasBox("se"))}${box("Drawdown", canvasBox("sd", 200))}</div>
  ${box("Performance by phase (net of base costs)", metricsTable(s.phases))}
  <div class="grid2">${box("Portfolio weights", canvasBox("wts", 320))}${box("Residual s-scores", canvasBox("ss", 320))}</div>
  ${box("Factor exposure", canvasBox("beta", 220) + `<p class="muted">Max |factor exposure| by phase: ${PH.filter(p => s.phases[p]).map(p => `${p} ${num(s.phases[p].net.max_factor_exposure, 4)}`).join(", ")}. Avg positions: ${PH.filter(p => s.phases[p]).map(p => `${p} ${num(s.phases[p].net.avg_positions, 0)}`).join(", ")}.</p>`)}
  ${box("Experimental and alternative models (never auto-selected)", table(exp, [{k: "variant", label: "Variant"}, {k: "val", label: "Val Sharpe", f: v => num(v)}, {k: "test", label: "Test Sharpe", f: v => num(v)}, {k: "err", label: "Note"}], {search: false}))}
  ${box("Configurations tried", trialsTable(r))}`;
}
function heat(cv, m) {
  if (!cv || !m) return; const ctx = cv.getContext("2d"), n = m.values.length, sz = cv.width / n;
  m.values.forEach((row, i) => row.forEach((v, j) => { const x = Math.max(-1, Math.min(1, v)); const r = x > 0 ? 255 : Math.round(255 * (1 + x)), b = x < 0 ? 255 : Math.round(255 * (1 - x)), g = Math.round(255 * (1 - Math.abs(x))); ctx.fillStyle = `rgb(${r},${g},${b})`; ctx.fillRect(j * sz, i * sz, sz + 0.5, sz + 0.5); }));
}

async function pagePerformance() {
  const L = DATA.latest; const [p, s, c] = await Promise.all([getRun(L.pairs), getRun(L.statarb), getRun(L.comparison)]);
  let html = "<h2>Performance</h2>";
  for (const [name, r, key] of [["Pairs Trading", p, "pp"], ["Statistical Arbitrage", s, "sp"]]) {
    if (!r || !r.summary) { html += box(name, '<p class="muted">No completed run.</p>'); continue; }
    const S = r.summary;
    const monthly = PH.filter(x => S.phases[x]).flatMap(x => Object.entries(S.phases[x].net.monthly).map(([m, v]) => ({phase: x, month: m, net: v, gross: S.phases[x].gross.monthly[m]})));
    const annual = PH.filter(x => S.phases[x]).flatMap(x => Object.entries(S.phases[x].net.annual).map(([y, v]) => ({phase: x, year: y, net: v, gross: S.phases[x].gross.annual[y]})));
    const reg = PH.filter(x => S.phases[x]).flatMap(x => Object.entries(S.phases[x].net.by_regime || {}).map(([g, v]) => ({phase: x, regime: g, ...v})));
    setTimeout(() => {
      const cs = S.cost_sensitivity || {}; const ks = Object.keys(cs);
      if (ks.length) barChart(document.getElementById(key + "c"), ks, [{label: "test Sharpe", data: ks.map(k => cs[k].sharpe), color: ks.map(k => cs[k].sharpe > 0 ? "#2f8f4e" : "#c2372f")}], {title: "Cost sensitivity (test period)"});
    });
    html += box(`${name} ${S.run_id}`, `${clsTag(S.classification.classification)}
      <h3>Gross (zero cost) by phase</h3>${metricsTable(S.phases, "gross")}
      <div class="grid2"><div>${canvasBox(key + "c", 240)}</div><div>${table(reg, [{k: "phase", label: "Phase"}, {k: "regime", label: "Volatility regime"}, {k: "days", label: "Days"}, {k: "annual_return", label: "Ann. return", f: v => pct(v)}, {k: "volatility", label: "Vol", f: v => pct(v)}, {k: "sharpe", label: "Sharpe", f: v => num(v)}], {search: false})}</div></div>
      <h3>Annual returns</h3>${table(annual, [{k: "phase", label: "Phase", f: v => `<b class="phase-${v}">${v}</b>`}, {k: "year", label: "Year"}, {k: "net", label: "Net", f: v => pct(v)}, {k: "gross", label: "Gross", f: v => pct(v)}], {search: false})}
      <h3>Monthly returns</h3>${table(monthly, [{k: "phase", label: "Phase", f: v => `<b class="phase-${v}">${v}</b>`}, {k: "month", label: "Month"}, {k: "net", label: "Net", f: v => `<span style="color:${v >= 0 ? "#1f8a4c" : "#c2372f"}">${pct(v, 2)}</span>`}, {k: "gross", label: "Gross", f: v => pct(v, 2)}])}
      <h3>Parameter stability</h3>${trialsTable(r)}`);
  }
  if (c && c.summary) html += box("Strategy comparison (no forced winner)", table(c.summary.table, [{k: "criterion", label: "Criterion"}, {k: "pairs", label: "Pairs", f: v => num(v, 4)}, {k: "statarb", label: "Stat arb", f: v => num(v, 4)}], {search: false}) +
    `<pre class="md">${esc(JSON.stringify(c.summary.details, null, 1))}</pre>`);
  return html;
}

/* -------- configuration: schema-driven form producing a validated override JSON -------- */
function resolve(schema, node) { while (node && node.$ref) node = schema.$defs[node.$ref.split("/").pop()]; if (node && node.anyOf) { const nn = node.anyOf.find(x => x.type !== "null"); return resolve(schema, nn); } return node; }
function leaves(schema, node, val, path = []) {
  node = resolve(schema, node); const out = [];
  if (node && node.properties && val && typeof val === "object" && !Array.isArray(val)) {
    for (const [k, sub] of Object.entries(node.properties)) {
      if (k === "costs" || k === "hard_to_borrow") { out.push({path: [...path, k], node: {type: "object"}, val: val[k]}); continue; }
      out.push(...leaves(schema, sub, val[k], [...path, k]));
    }
  } else if (node && node.additionalProperties && val && typeof val === "object" && !Array.isArray(val)) {
    out.push({path, node: {type: "object"}, val});
  } else out.push({path, node: node || {}, val});
  return out;
}
function check(node, raw) {
  const t = node.type, v = raw;
  if (node.enum) return node.enum.includes(v) ? null : `one of ${node.enum.join(", ")}`;
  if (t === "integer" || t === "number") {
    if (v === "" || v == null) return null;
    const x = Number(v); if (!isFinite(x)) return "number required"; if (t === "integer" && !Number.isInteger(x)) return "integer required";
    if (node.minimum != null && x < node.minimum) return `≥ ${node.minimum}`; if (node.maximum != null && x > node.maximum) return `≤ ${node.maximum}`;
    if (node.exclusiveMinimum != null && x <= node.exclusiveMinimum) return `> ${node.exclusiveMinimum}`; if (node.exclusiveMaximum != null && x >= node.exclusiveMaximum) return `< ${node.exclusiveMaximum}`;
  }
  if (node.format === "date" && !/^\d{4}-\d{2}-\d{2}$/.test(v)) return "YYYY-MM-DD";
  if (node.pattern && !(new RegExp(node.pattern)).test(v)) return `must match ${node.pattern}`;
  return null;
}
async function pageConfig(which) {
  which = which || "research"; const S = await getSchema(); const schema = S[which], defaults = S.defaults[which];
  const fields = leaves(schema, schema, defaults);
  setTimeout(() => {
    $("#cfgpick").onchange = e => location.hash = "#config/" + e.target.value;
    const gen = () => {
      const ov = {}; let errs = 0;
      fields.forEach((f, i) => {
        const el = document.getElementById("f" + i); const err = document.getElementById("e" + i); let v = el.value, parsed;
        const t = resolve(schema, f.node)?.type || f.node.type;
        try { parsed = t === "object" || t === "array" || Array.isArray(f.val) ? JSON.parse(v) : t === "boolean" ? v === "true" : (t === "integer" || t === "number") ? (v === "" ? null : Number(v)) : v; } catch (e) { parsed = undefined; }
        const msg = parsed === undefined ? "invalid JSON" : (typeof parsed !== "object" ? check(resolve(schema, f.node) || {}, t === "string" || !t ? v : parsed) : null);
        el.classList.toggle("bad", !!msg); err.textContent = msg || ""; if (msg) errs++;
        if (!msg && JSON.stringify(parsed) !== JSON.stringify(f.val)) { let o = ov; f.path.slice(0, -1).forEach(k => o = (o[k] = o[k] || {})); o[f.path[f.path.length - 1]] = parsed; }
      });
      $("#out").value = JSON.stringify(ov, null, 1);
      $("#status").innerHTML = errs ? `<b style="color:#c2372f">${errs} invalid field(s)</b>` : `<b style="color:#1f8a4c">Valid against the published schema.</b> Server-side validation runs again when the workflow starts.`;
    };
    document.querySelectorAll("#cfgform input, #cfgform select").forEach(el => el.oninput = gen);
    $("#dl").onclick = () => { const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([$("#out").value], {type: "application/json"})); a.download = `${which}-override.json`; a.click(); };
    $("#cp").onclick = () => navigator.clipboard?.writeText($("#out").value);
    gen();
  });
  const input = (f, i) => {
    const n = resolve(schema, f.node) || {}; const v = f.val;
    if (n.enum) return `<select id="f${i}">${n.enum.map(o => `<option ${o === v ? "selected" : ""}>${esc(o)}</option>`).join("")}</select>`;
    if (n.type === "boolean") return `<select id="f${i}"><option ${v ? "selected" : ""}>true</option><option ${!v ? "selected" : ""}>false</option></select>`;
    const txt = typeof v === "object" && v !== null ? JSON.stringify(v) : v ?? "";
    return `<input id="f${i}" value="${esc(txt)}" title="${esc(n.description || "")}">`;
  };
  const target = {research: "research_override", pairs: "strategy_override (Pairs Trading research workflow)", statarb: "strategy_override (Statistical Arbitrage research workflow)"}[which];
  return `<h2>Configuration</h2><div class="row"><select id="cfgpick">${["research", "pairs", "statarb"].map(x => `<option ${x === which ? "selected" : ""} value="${x}">${{research: "Research: universe, periods, capital, costs, limits", pairs: "Pairs Trading parameters and search", statarb: "Stat arb parameters and search"}[x]}</option>`).join("")}</select></div>
  <p class="muted">The dashboard is static, so it cannot start runs. Edit values, then paste the generated JSON into the <b>${esc(target)}</b> input when you start the workflow from the repository's Actions tab ("Run workflow"). Only changed fields are included. Lists such as search grids are JSON.</p>
  <div class="card"><div class="form" id="cfgform">${fields.map((f, i) => `<label>${esc(f.path.join("."))}${input(f, i)}<span class="err" id="e${i}"></span></label>`).join("")}</div></div>
  <div class="card" style="margin-top:12px"><div id="status"></div><textarea id="out" readonly></textarea><div class="row"><button id="cp">Copy</button><button id="dl" class="sec">Download JSON</button></div></div>`;
}

async function pageHistory() {
  const rows = [...DATA.runs].reverse().map(r => ({...r, period: r.data_period ? `${r.data_period.first} → ${r.data_period.last}` : "", sharpe: r.headline?.net_sharpe ? JSON.stringify(Object.fromEntries(Object.entries(r.headline.net_sharpe).map(([k, v]) => [k, +num(v)]))) : JSON.stringify(r.headline ?? "")}));
  return `<h2>Research history</h2><p class="muted">Every run has its own immutable directory under <code>results/&lt;strategy&gt;/&lt;run_id&gt;</code>; nothing is overwritten.</p>` +
    table(rows, [{k: "run_id", label: "Run", f: v => `<a href="#run/${v}">${esc(v)}</a>`}, {k: "strategy", label: "Strategy"}, {k: "strategy_version", label: "Version"}, {k: "code_version", label: "Code"},
      {k: "status", label: "Status"}, {k: "classification", label: "Classification", f: v => typeof v === "string" ? clsTag(v) : esc(JSON.stringify(v ?? ""))}, {k: "period", label: "Data period"}, {k: "sharpe", label: "Headline"}, {k: "finished_at", label: "Finished"}]);
}
async function pageRun(id) {
  const r = await getRun(id); if (!r) return `<div class="empty">Run ${esc(id)} not found.</div>`;
  const m = r.manifest;
  return `<h2>Run ${esc(id)}</h2>${box("Manifest", `<pre class="md">${esc(JSON.stringify(m, null, 1))}</pre>`)}
  ${m.errors?.length ? box("Errors", `<pre class="md">${esc(m.errors.join("\n"))}</pre>`) : ""}
  ${r.summary ? box("Configuration and selected parameters", `<pre class="md">${esc(JSON.stringify({selected: r.summary.selected_params, periods: r.summary.periods, costs: r.summary.cost_assumptions, borrow: r.summary.borrow_assumption}, null, 1))}</pre>`) : ""}
  ${r.plan ? box("Download plan", `<pre class="md">${esc(JSON.stringify(r.plan, null, 1))}</pre>`) : ""}
  ${r.download_status ? box("Download status and API usage", `<pre class="md">${esc(JSON.stringify(r.download_status, null, 1))}</pre>`) : ""}
  ${r.alpaca_validation ? box("Alpaca cross-provider validation", `<pre class="md">${esc(JSON.stringify(r.alpaca_validation, null, 1))}</pre>`) : ""}
  ${r.quality ? box("Data quality (per symbol)", table(Object.entries(r.quality).map(([s, q]) => ({symbol: s, ...q, abnormal_moves: Object.keys(q.abnormal_moves || {}).length})), ["symbol", "status", "rows", "first", "last", "duplicates", "missing_sessions", "missing_pct", "nonpositive_prices", "bad_ohlc", "abnormal_moves", "longest_gap_sessions", "suspected_suspension"].map(k => ({k, label: k, f: k === "missing_pct" ? v => pct(v, 2) : undefined})))) : ""}
  ${r.report_md ? box("Report", `<pre class="md">${esc(r.report_md)}</pre>`) : ""}`;
}

async function route() {
  killCharts();
  const [page, arg] = (location.hash.slice(1) || "overview").split("/");
  document.querySelectorAll("nav a").forEach(a => a.classList.toggle("active", a.getAttribute("href") === "#" + page));
  const app = $("#app");
  try {
    const f = {overview: pageOverview, pairs: pagePairs, statarb: pageStatArb, performance: pagePerformance, config: pageConfig, history: pageHistory, run: pageRun}[page] || pageOverview;
    app.innerHTML = await f(arg);
  } catch (e) { app.innerHTML = `<div class="empty">${esc(e.message)}</div>`; }
}
(async () => {
  try { DATA = await getIndex(); } catch (e) { $("#app").innerHTML = `<div class="empty">${esc(e.message)}</div>`; return; }
  $("#foot").textContent = `Data generated ${DATA.generated_at} · last successful update ${DATA.overview.last_successful_update ?? "n/a"} · ${DATA.runs.length} runs`;
  window.addEventListener("hashchange", route); route();
})();
