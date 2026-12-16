"use strict";
const $ = (selector) => document.querySelector(selector);
const box = $("#content"),
  modal = $("#modal"),
  message = $("#notice");
const sections = [
  "Overview",
  "Schema changes",
  "Field mappings",
  "Impact graph",
  "History & replay",
  "Provenance",
  "Activity log",
  "Model lab",
  "Benchmarks",
];
const icons = [
  "M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z",
  "M3 4h18v16H3zM3 9h18M9 9v11M3 14h18",
  "M3 6h14l-3-3m3 3-3 3M21 18H7l3 3m-3-3 3-3",
  "M9 2h6v6H9zM2 16h6v6H2zM16 16h6v6h-6zM12 8v4M5 16v-4h14v4",
  "M3 5v5h5M3 10a9 9 0 1 1 1 7M12 7v6l4 2",
  "M3 6l9-4 9 4-9 5zM3 11l9 5 9-5M3 16l9 5 9-5",
  "M3 12h5l3-9 3 18 3-9h4",
  "M9 3h6M10 3v7L3 20h18L14 10V3M8 14h8",
  "M4 20V9h3v11zM11 20V4h3v16zM18 20V12h3v8z",
];
const months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"];
const esc = (x) =>
  String(x).replace(
    /[&<>"']/g,
    (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c],
  );
const fmt = (x) => (x == null ? "—" : Number(x).toLocaleString("en-US", { maximumFractionDigits: 2 }));
const delta = (x) =>
  '<b class="' +
  (Number(x) > 0 ? "pos" : Number(x) < 0 ? "neg" : "") +
  '">' +
  (Number(x) > 0 ? "+" : "") +
  fmt(x) +
  "</b>";
const pct = (n) => (n == null ? "—" : (100 * n).toFixed(1) + "%");
const badge = (s) =>
  `<span class="badge ${esc(s)}">${esc(s === "approve" ? "Approved" : s === "reject" ? "Rejected" : s[0].toUpperCase() + s.slice(1))}</span>`;
const btn = (action, label, cls = "", value = "") =>
  `<button type="button" data-act="${action}" data-value="${esc(value)}" class="${esc(cls)}">${esc(label)}</button>`;
const table = (head, rows) =>
  `<div class="scroll" role="region" tabindex="0" aria-label="${esc(head.join(", "))}"><table><thead><tr>${head.map((t) => `<th scope="col">${esc(t)}</th>`).join("")}</tr></thead><tbody>${rows.map((row) => `<tr>${row.map((cell) => `<td>${cell}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`;
const head = (title, extra = "") => `<div class="cardhead"><h2>${esc(title)}</h2>${extra}</div>`;
const card = (title, body, extra = "") => `<section class="card">${head(title, extra)}${body}</section>`;
const line = (label, value) =>
  `<div class="summaryline"><span>${esc(label)}</span><strong>${value}</strong></div>`;
const stat = (title, value, caption) =>
  `<div class="stat"><div class="small">${esc(title)}</div><div class="big">${value}</div><div class="small">${esc(caption)}</div></div>`;
const pad = (body) => `<div class="pad">${body}</div>`;
let data,
  model,
  bench,
  caseRun,
  section = 0,
  month = 5,
  focusNode = "Elm",
  pending,
  request = 0;
let busy = false;
const selection = () => ({ source: $("#source").value, edition: Number($("#edition").value) });
const period = () => "2026-0" + (month + 1);
const current = () => data.effects.filter((e) => e.period === period());
const find = (name) => current().find((e) => e.name === name);
const events = () => data.events.filter((e) => e.source === data.source && e.edition === data.edition);
const decided = (scope) => events().find((e) => e.scope === scope);
const canAccept = () => data.eligible && !events().some((e) => e.choice === "reject");
const key = $('meta[name="review-key"]').content;
async function api(route, payload = {}) {
  const r = await fetch("/api/" + route, {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-Review": key },
    body: JSON.stringify(payload),
  });
  const result = await r.json();
  if (!r.ok) throw Error(result.error + " (" + r.status + ")");
  return result;
}
function menu() {
  $("#menu").innerHTML = sections
    .map(
      (title, i) =>
        (i === 0
          ? '<div class="group">Review</div>'
          : i === 4
            ? '<div class="group">Evidence</div>'
            : i === 7
              ? '<div class="group">Evaluation</div>'
              : "") +
        `<button class="nav ${i === section ? "active" : ""}" data-act="nav" data-value="${i}" ${i === section ? 'aria-current="page"' : ""}><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="${icons[i]}"/></svg>${esc(title)}</button>`,
    )
    .join("");
  $("#location").textContent = sections[section];
  document.title = sections[section] + " · SeriesWeave";
  $(".nav.active").scrollIntoView({ block: "nearest", inline: "nearest" });
}
function failure(err) {
  message.textContent = "Request failed · " + err.message + ". Refresh to check current state.";
  box.innerHTML = card(
    "Workspace unavailable",
    pad(
      "Check the local session before retrying. A decision may have been recorded. " +
        btn("reload", "Refresh workspace"),
    ),
  );
  box.focus();
}
async function load() {
  const id = ++request;
  menu();
  message.textContent = "";
  box.setAttribute("aria-busy", "true");
  box.innerHTML = "<h2>Loading workspace…</h2>";
  try {
    const record = await api("review", selection());
    const lab = section === 7 ? await api("models") : null;
    if (id !== request) return;
    data = record;
    model = lab;
    caseRun = data.recovery.at(-1);
    render();
  } catch (err) {
    if (id === request) failure(err);
  } finally {
    if (id === request) box.setAttribute("aria-busy", "false");
  }
}
function monthBar() {
  return (
    '<div class="months">' +
    months
      .map(
        (name, i) =>
          `<button data-act="month" data-value="${i}" aria-pressed="${i === month}" class="${i === month ? "selected" : ""}">${name}</button>`,
      )
      .join("") +
    "</div>"
  );
}
function trend() {
  const series = data.effects.filter((e) => e.name === focusNode);
  const values = series
    .flatMap((r) => [r.before, r.after])
    .filter((v) => v != null)
    .map(Number);
  if (!values.length) return pad("No released values.");
  const step = Math.max(1, Math.ceil((Math.max(...values) - Math.min(...values)) / 4 / 10) * 10);
  const min = Math.floor(Math.min(...values) / step) * step;
  const x = (i) => 58 + 102 * i,
    y = (v) => 190 - (32 * (Number(v) - min)) / step;
  let svg = `<svg viewBox="0 0 610 210" role="img" aria-label="${esc(focusNode)} previous and revised monthly trend. Table values follow.">`;
  for (let i = 0; i <= 5; i++)
    svg += `<path d="M54 ${190 - i * 32}H591" stroke="#e7ebf3"/><text class="axis" text-anchor="end" x="45" y="${194 - i * 32}">${fmt(min + i * step)}</text>`;
  svg += `<path d="M${x(month)} 20V195" stroke="#96a7c4" stroke-dasharray="4 4"/>`;
  for (const k of ["before", "after"]) {
    const color = k === "before" ? "#7869db" : "#078676";
    series.forEach((r, i) => {
      if (r[k] == null) return;
      if (i > 0 && series[i - 1][k] != null)
        svg += `<path d="M${x(i - 1)} ${y(series[i - 1][k])}L${x(i)} ${y(r[k])}" stroke="${color}" stroke-width="3" ${k === "before" ? 'stroke-dasharray="6 5"' : ""}/>`;
      svg += `<circle cx="${x(i)}" cy="${y(r[k])}" r="${i === month ? 6 : 4}" fill="#fff" stroke="${color}" stroke-width="2.5"><title>${months[i]} ${esc(k)} ${fmt(r[k])}</title></circle>`;
    });
  }
  const picker = `<select aria-label="Chart series" id="series">${current()
    .map((e) => `<option ${e.name === focusNode ? "selected" : ""}>${esc(e.name)}</option>`)
    .join("")}</select>`;
  return card(
    "Monthly trend",
    `<div class="plot"><div class="legend"><span><i class="dot"></i>Previous</span><span><i class="dot new"></i>Revised</span>${esc(data.meta[2])}</div>${svg}</svg>${monthBar()}</div>`,
    picker,
  );
}
function offset(n) {
  return Number.isSafeInteger(n) && n >= 0 && n <= 65536 ? String(n) : "invalid";
}
function proof(r) {
  return (
    `<h2>${esc(r.name)} · ${months[month]}</h2><p>${esc(r.issues.join(", ") || "SHA-256 verified · row spans in bytes")}</p>` +
    r.spans
      .map(([d, x, y, j, k]) => line(d, `[${offset(x)}, ${offset(y)}) → [${offset(j)}, ${offset(k)})`))
      .join("") +
    data.history
      .slice(data.edition - 2, data.edition)
      .map((v) => `<p>E${Number(v.edition)} · ${esc(v.published)}</p><code>${esc(v.hash)}</code>`)
      .join("")
  );
}
function overview() {
  const r = find("Network"),
    rows = current().slice(0, 4),
    changed = rows.filter((e) => e.status === "changed");
  const stats =
    stat("Previous total", fmt(r.before), "Edition " + (Number(data.edition) - 1)) +
    stat("Revised total", fmt(r.after), "Edition " + data.edition) +
    stat("Net change", delta(r.delta), data.meta[2]) +
    stat("Districts revised", changed.length + " / " + rows.length, months[month] + " 2026");
  const reason = r.issues.length
    ? "Missing or suppressed evidence. Totals are withheld."
    : r.reachable && r.status === "unchanged"
      ? "Regional changes cancel. The network total is reachable and stays unchanged."
      : r.status === "changed"
        ? "District revisions change the network total."
        : "No district value changed this month.";
  const summary =
    `<h2>Revision impact</h2><p>${months[month]} 2026 · ${esc(data.meta[2])}</p><div class="callout">${reason}</div>` +
    rows.map((e) => line(e.name, e.issues.length ? badge(e.status) : delta(e.delta))).join("") +
    btn("nav", "Explore impact graph →", "link", 3);
  const detail = table(
    ["Series", "Previous", "Revised", "Change", "Result", "Evidence"],
    current().map((e) => [
      `<strong>${esc(e.name)}</strong>`,
      fmt(e.before),
      fmt(e.after),
      delta(e.delta),
      badge(e.status),
      btn("proof", "Inspect ↗", "link", e.name),
    ]),
  );
  return (
    `<div class="stats">${stats}</div><div class="split">${trend()}<section class="card pad">${summary}</section></div>` +
    card("Revision details", detail, badge(r.status))
  );
}
function fields() {
  return (
    card(
      "One-to-one assignment",
      table(
        ["Source", "Target", "Evidence", "Local gap", "Global gap", "Disposition"],
        data.mappings.map((m, i) => [
          btn("candidate", m.label + (m.target ? "" : " · field " + (i + 1)) + " ↗", "link", m.id),
          esc(m.target || "Unresolved"),
          esc(m.evidence),
          fmt(m.local_gap),
          fmt(m.global_gap),
          badge(decided(m.id)?.choice || m.status),
        ]),
      ),
    ) +
    pad(
      "Scores are basis points. Only positive utility above 7,000 participates. Local gap compares the next option in this row. Global gap is the optimum lost if the chosen edge is removed. Tied plans stay on hold.",
    ) +
    `<p>Optimal total utility · ${fmt(data.mappings[0].utility)} bp</p>`
  );
}
function graph() {
  const node = (r) =>
    `<button type="button" data-act="node" data-value="${esc(r.name)}" aria-pressed="${focusNode === r.name}" class="${esc(r.status)}${focusNode === r.name ? " selected" : ""}"><span>${esc(r.name)} · ${fmt(r.after)}</span><small>${esc(r.status)} ${r.delta != null ? delta(r.delta) : ""}</small></button>`;
  const group = (names, k) =>
    `<div class="nodes ${esc(k)}">${names.map((n) => node(find(n))).join("")}</div>`;
  const links = (d) =>
    `<svg class="branches" viewBox="0 0 800 42" preserveAspectRatio="none" aria-hidden="true"><path d="${d}" fill="none" stroke="#8ca7bc" stroke-width="2"/></svg>`;
  const top = find("Network"),
    mid = top.children;
  const diagram =
    group(["Network"], "") +
    links("M400 0V20H200V42M400 20H600V42") +
    group(mid, "two") +
    links("M200 0V20H100V42M200 20H300V42M600 0V20H500V42M600 20H700V42") +
    group(
      mid.flatMap((n) => find(n).children),
      "four",
    );
  const r = find(focusNode);
  return (
    card(
      "Dependencies · " + months[month],
      `<div class="scroll" tabindex="0" role="region" aria-label="Network dependency tree"><div class="nodebox">${diagram}</div></div><p class="hint">Select a node to inspect its inputs. A changed input can leave its parent total unchanged.</p>` +
        monthBar(),
    ) +
    card(
      focusNode,
      pad(
        line("Change", delta(r.delta)) +
          line("Reachable", r.reachable == null ? "Unknown" : r.reachable ? "Yes" : "No") +
          line("Inputs", esc(r.children.join(", ") || "Source observation")) +
          line(
            "Feeds",
            esc(
              current()
                .filter((parent) => parent.children.includes(focusNode))
                .map((parent) => parent.name)
                .join(", ") || "Top-level total",
            ),
          ) +
          btn("proof", "Inspect evidence", "link", r.name),
      ),
      badge(r.status),
    )
  );
}
function historyView() {
  return (
    card(
      "Release timeline",
      table(
        ["Edition", "Released", "Schema", "Rows", "Compare"],
        data.history.map((h) => [
          `E${Number(h.edition)}`,
          esc(h.published),
          esc(h.schema),
          fmt(h.rows),
          h.edition === 1 ? "Starting edition" : btn("replay", "Replay E" + h.edition, "link", h.edition),
        ]),
      ),
    ) + pad("Replay rebuilds the comparison from pinned inputs. Review decisions stay in the session log.")
  );
}
function reliability(report) {
  const dots = (series, color) =>
    series.bins
      .filter((b) => b.n > 0)
      .map(
        (b) =>
          `<circle cx="${35 + 240 * b.predicted}" cy="${258 - 240 * b.observed}" r="5" fill="${color}" stroke="white" stroke-width="1.5"><title>${fmt(b.n)} pairs · ${pct(b.predicted)} forecast · ${pct(b.observed)} observed</title></circle>`,
      )
      .join("");
  const plot = `<svg viewBox="0 0 300 292" role="img" aria-label="Reliability diagram. Horizontal axis forecasts, vertical axis observed fraction, diagonal is perfect calibration.">
  <path d="M35 18V258H275 M35 138H275 M155 18V258" stroke="#d7dfec" fill="none"/>
  <path d="M35 258L275 18" stroke="#8191ab" stroke-dasharray="4 4"/>
  <g class="axis"><text x="7" y="24">1.0</text><text x="7" y="142">0.5</text><text x="20" y="273">0</text><text x="148" y="273">0.5</text><text x="263" y="273">1.0</text></g>
  ${dots(report.raw, "#7267da")}${dots(report.calibrated, "#088979")}</svg>`;
  return card(
    "Reliability · pointwise model",
    `<div class="split pad"><div>${plot}<div class="legend"><span><i class="dot"></i>Raw</span><span><i class="dot new"></i>Calibrated</span></div></div>
 <div><h3>Observed frequency vs forecast</h3><p>Each point represents a populated bin. The dashed line shows perfect agreement.</p>${line("Raw ECE", pct(report.raw.ece))}${line("Adjusted ECE", pct(report.calibrated.ece))}
 <p>These scores describe candidate pairs. An edition still needs compatible fields and explicit review.</p></div></div>`,
    badge("rejected"),
  );
}

function residualPanel(report) {
  if (!report)
    return card(
      "Residual evidence unavailable",
      pad("Pinned comparison missing or changed. Cascade remains active."),
    );
  const entries = Object.entries(report.summary);
  const arms = entries
    .map(([name, m]) => {
      const a = m.actions;
      return `<article><div class="row"><h3>${esc(name)}</h3>${badge(m.status)}</div>
    <strong class="result">${fmt(a.correct)} <small>/ ${fmt(a.n)} correct</small></strong>
    <meter value="${Number(a.correct)}" max="${Number(a.n)}" aria-label="${esc(name)} correct"></meter>
    <p>${fmt(a.wrong)} wrong · ${fmt(a.holds)} held</p>
    ${line("Rank correct", fmt(m.rank))}${line("Shifted", fmt(m.shift) + " / 48")}
    ${line("Brier", Number(m.calibrated.brier).toFixed(4))}${line("ECE", pct(m.calibrated.ece))}
    <p>${m.failed.length ? "Failed · " + esc(m.failed.join(", ")) : "Training-only alias frequencies"}</p>
    <details><summary>Calibration bins</summary>${m.calibrated.bins
      .filter((b) => b.n)
      .map((b) =>
        line(fmt(b.n) + " pairs", pct(b.predicted) + " estimated · " + pct(b.observed) + " observed"),
      )
      .join("")}</details></article>`;
    })
    .join("");
  return card(
    "Residual comparison · synthetic freight",
    pad(
      `<p>${fmt(report.base.correct)} cascade decisions locked across ${fmt(report.base.n)} cases. Neither model beat the lookup control. No learned scores enter reviews.</p><div class="arms">${arms}</div><p>Calibration measures pairs on the final groups using frequencies frozen earlier. Rank removes the cut. Shift uses rarer aliases.</p>`,
    ),
  );
}

function lab() {
  if (!model?.available)
    return card("Model evidence unavailable", pad("Integrity check failed. Deterministic fallback only."));
  const report = model.reports.point;
  return (
    card(
      "Active route · deterministic cascade",
      pad(
        "Both advanced candidates failed qualification. Calibration bins use validation data only. These results cover 72 fictional source decisions.",
      ),
      badge("stable"),
    ) +
    residualPanel(model.residual) +
    card(
      "Evaluation",
      table(
        ["Route", "Correct", "Wrong", "Held", "Coverage", "F1", "Risk", "Brier"],
        Object.entries(model.reports).map(([k, r]) => [
          esc(k),
          fmt(r.policy.correct),
          fmt(r.policy.wrong),
          fmt(r.policy.holds),
          pct(r.policy.coverage),
          pct(r.policy.f1),
          pct(r.policy.risk),
          Number(r.calibrated.brier).toFixed(4),
        ]),
      ),
    ) +
    reliability(report) +
    card(
      "Pointwise reliability · raw scores",
      pad(
        report.raw.bins
          .map((bin, i) =>
            line(
              20 * i + "–" + (20 * i + 20) + "% · " + fmt(bin.n) + " edges",
              pct(bin.predicted) + " forecast / " + pct(bin.observed) + " observed",
            ),
          )
          .join("") +
          `<p>Replayed lifecycle · ${model.events.map((e) => esc(e.reason) + " (" + esc(e.after) + ")").join(" → ")}</p>`,
      ),
      badge("rejected"),
    )
  );
}
function page() {
  switch (section) {
    case 0:
      return overview();
    case 1:
      return (
        card(
          "Schema " + esc(data.schema.from) + " → " + esc(data.schema.to),
          pad(
            [...data.schema.renamed, ...data.schema.classification]
              .map((s, i) => line(i === 2 ? "Classification" : "Field rename", esc(s)))
              .join("") || "No schema change between these editions.",
          ),
        ) +
        card(
          "Series contract",
          pad(
            line("Publisher", esc(data.meta[0])) +
              line("Release format", esc(data.meta[3])) +
              line("Frequency", "Monthly") +
              line("Unit", esc(data.meta[2])) +
              line("Hierarchy", "Network / region / district"),
          ),
        )
      );
    case 2:
      return fields();
    case 3:
      return graph();
    case 4:
      return historyView();
    case 5:
      return card(
        "Source lineage",
        monthBar() + pad(proof(find(focusNode))),
        btn("nav", "Choose observation", "link", 3),
      );
    case 6:
      return (
        card(
          "Session decisions",
          data.events.length
            ? table(
                ["Sequence", "Source", "Edition", "Scope", "Decision", "Feedback"],
                data.events.map((d, i) => [
                  i + 1,
                  esc(d.source),
                  "E" + Number(d.edition),
                  esc(d.scope),
                  badge(d.choice),
                  d.feedback
                    ? `<details><summary>v${Number(d.feedback.version)} · ${esc(d.feedback.reason)}</summary><code>${esc(d.feedback.view)}</code></details>`
                    : "Legacy",
                ]),
              )
            : pad("No decisions yet. Review an edition or a field mapping to begin."),
        ) +
        card(
          "Recovery rehearsal",
          pad(
            caseRun
              ? `<strong>Rollback verified · ${Number(caseRun.count)} decisions restored</strong>`
              : "Interrupt a transaction on a disposable copy, then verify the restored session.",
          ),
          btn("recover", "Test recovery"),
        ) +
        (data.recovery.length
          ? card(
              "Recent rehearsals",
              table(
                ["Run", "Decisions restored", "Rollback"],
                data.recovery.map((item, i) => [
                  i + 1,
                  fmt(item.count),
                  item.rollback ? "Verified" : "Failed",
                ]),
              ),
            )
          : "")
      );
    case 7:
      return lab();
    case 8:
      return card(
        "Local performance",
        bench
          ? table(
              ["Workload", "Median", "p95", "Maximum"],
              bench.map((r) => [esc(r.name), ...[r.p50, r.p95, r.max].map((n) => n.toFixed(3) + " ms")]),
            )
          : pad("No measurements in this session. Run 30 warmed observations per workload."),
        btn("measure", "Run benchmark", "primary"),
      );
  }
}
function render() {
  const status = decided("edition")?.choice || (!canAccept() ? "hold" : "pending");
  const title = section === 0 ? data.meta[1] + " revisions" : sections[section];
  box.innerHTML =
    `<div class="row title"><div><h1>${esc(title)}</h1><p>${esc(data.meta[0])} · E${Number(data.edition) - 1} → E${Number(data.edition)} · Jan–Jun 2026</p></div><div class="actions">${badge(status)}${!decided("edition") ? btn("decision", "Review edition", "primary", "edition") : ""}</div></div>` +
    page();
}
function show(title, body, buttons = "") {
  modal.innerHTML = `<h2 id="question">${esc(title)}</h2>${body}<div class="actions">${btn("close", "Close")}${buttons}</div>`;
  if (!modal.open) modal.showModal();
}
function evidence(m) {
  const rows = Object.entries(m.scores)
    .sort((a, b) => b[1] - a[1])
    .map(([label, score]) => {
      const chosen = m.optimal.includes(label);
      const basis = esc(m.rules[label]);
      return [
        esc(label),
        basis,
        fmt(score),
        fmt(score - 7000),
        chosen ? (m.target ? "Selected" : "Tied") : "—",
      ];
    });
  return (
    line("Evidence", esc(m.evidence)) +
    line("Optimal alternatives", esc(m.optimal.map((x) => x ?? "Unmatched").join(", "))) +
    table(["Target", "Rule", "Score", "Net", "Plan"], rows) +
    `<p>Compatible unit, period, grain and definition required. One target per source. Unmatched earns zero. Scores are rule points, never probabilities.</p>` +
    (m.target
      ? line("Global loss on removal", fmt(m.global_gap) + " bp") +
        line("Local lead", fmt(m.local_gap) + " bp")
      : `<p class="holdnote">${m.optimal.length > 1 ? "Multiple optimal plans. The region cannot distinguish these districts." : "No unique positive assignment."}</p>`)
  );
}
function decision(scope) {
  pending = scope;
  const m = data.mappings.find((m) => m.id === scope);
  const ok = m ? m.target : canAccept();
  const note = m ? evidence(m) : `<p>${esc(data.meta[0])} · E${Number(data.edition)} · All six months</p>`;
  const already = decided(scope) || decided("edition");
  show(
    m ? "Mapping · " + m.label + " · field " + (data.mappings.indexOf(m) + 1) : "Review edition",
    note +
      (already
        ? ""
        : `<label class="reason">Review reason<select id="reason">
    <option value="other">Other / unspecified</option>
    ${ok ? '<option value="identity">Approve · identity verified</option><option value="lineage">Approve · source checked</option>' : ""}
    <option value="ambiguous">Reject · ambiguous mapping</option>
    <option value="inconsistent">Reject · conflicting evidence</option></select></label>`) +
      `<p>${already ? "Decision recorded." : ok ? "Record a session-only decision. It cannot be edited." : "Approval is blocked by unresolved or rejected evidence."}</p>`,
    already
      ? ""
      : btn("commit", "Reject", "deny", "reject") +
          (ok ? btn("commit", "Approve", "primary", "approve") : ""),
  );
}
document.addEventListener("change", (e) => {
  if (e.target.id === "reason") {
    const reason = e.target.value;
    for (const b of modal.querySelectorAll('[data-act="commit"]')) {
      b.disabled =
        reason !== "other" && (b.dataset.value === "approve") !== ["identity", "lineage"].includes(reason);
    }
  } else if (e.target.id === "series") {
    focusNode = e.target.value;
    render();
    $("#series").focus();
  } else if (["source", "edition"].includes(e.target.id)) {
    month = 5;
    focusNode = "Elm";
    load();
  }
});
document.addEventListener("click", async (e) => {
  const button = e.target.closest("button[data-act]");
  if (!button || busy) return;
  const { act, value } = button.dataset;
  if (act === "nav") {
    section = Number(value);
    await load();
    box.focus();
    window.scrollTo(0, 0);
  }
  if (act === "month") {
    month = Number(value);
    render();
    $(".months .selected").focus();
  }
  if (act === "node") {
    focusNode = value;
    render();
    $(".nodes .selected").focus();
  }
  if (act === "proof") show("Provenance", proof(find(value)));
  if (act === "close") modal.close();
  if (act === "candidate" || act === "decision") decision(value);
  if (act === "replay") {
    $("#edition").value = value;
    section = 0;
    await load();
  }
  if (act === "reload") await load();
  if (!["commit", "recover", "measure"].includes(act)) return;
  busy = true;
  for (const field of document.querySelectorAll(".filters select")) field.disabled = true;
  button.disabled = true;
  if (modal.open) modal.close();
  message.textContent = "Working…";
  try {
    if (act === "commit") {
      await api("decision", {
        source: data.source,
        edition: data.edition,
        scope: pending,
        choice: value,
        op: crypto.randomUUID(),
        revision: data.events.length,
        feedback: { version: 1, reason: $("#reason").value, view: data.view },
      });
      caseRun = null;
      await load();
    } else {
      if (act === "recover") caseRun = await api("recover");
      else bench = await api("benchmark");
      message.textContent = "";
      render();
    }
  } catch (err) {
    failure(err);
  } finally {
    busy = false;
    for (const field of document.querySelectorAll(".filters select")) field.disabled = false;
    button.disabled = false;
  }
});
load();
