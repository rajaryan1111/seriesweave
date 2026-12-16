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
  "Eurostat pilot",
  "Classification",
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
  "M2 9L12 3L22 9ZM4 20H20M6 10V18M12 10V18M18 10V18",
  "M3 6h4v4H3zM17 3h4v4h-4zM17 16h4v4h-4zM7 8Q12 8 17 5M7 8Q12 8 17 18",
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
let busy = false,
  pilot,
  revisions = false;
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
  $("#menu").innerHTML = [0, 1, 2, 3, 10, 4, 5, 6, 9, 7, 8]
    .map(
      (i) =>
        (i === 0
          ? '<div class="group">Review</div>'
          : i === 4
            ? '<div class="group">Evidence</div>'
            : i === 7
              ? '<div class="group">Evaluation</div>'
              : "") +
        `<button class="nav ${i === section ? "active" : ""}" data-act="nav" data-value="${i}" ${i === section ? 'aria-current="page"' : ""}><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="${icons[i]}"/></svg>${esc(sections[i])}</button>`,
    )
    .join("");
  $("#location").textContent = sections[section];
  document.title = sections[section] + " · SeriesWeave";
  $(".nav.active").scrollIntoView({ block: "nearest", inline: "nearest" });
}
function failure(err) {
  message.textContent = err.message.startsWith("review_hold")
    ? "Review held · this graph exceeds the exact solver limits."
    : err.message.startsWith("stale")
      ? "The session changed. Refresh before making another decision."
      : err.message.includes("(429)")
        ? "Benchmark cooling down. Wait three seconds and retry."
        : "Could not verify the local response. Refresh to check current state.";
  box.innerHTML = card(
    "Workspace unavailable",
    pad(
      "Check the local session before retrying. A decision may have been recorded. " +
        btn("reload", "Refresh workspace"),
    ),
  );
  box.focus();
}
async function load(prefix = null) {
  const id = ++request;
  menu();
  $(".filters").hidden = section >= 7;
  document.body.classList.toggle("piloting", section >= 7);
  $(".foot p").textContent = section === 9 ? "Private development" : "Fictional data · Private";
  message.textContent = "";
  box.setAttribute("aria-busy", "true");
  box.innerHTML = "<h2>Loading workspace…</h2>";
  try {
    if (section === 7) {
      const result = await api("models");
      if (id !== request) return;
      model = result;
      render();
      return;
    }
    if (section === 8) {
      render();
      return;
    }
    if (section === 10) {
      const record = await api("classification", prefix === null ? {} : { at: prefix });
      if (id !== request) return;
      atlas = record;
      render();
      return;
    }
    if (section === 9) {
      const record = await api("pilot");
      if (id !== request) return;
      pilot = record;
      render();
      return;
    }
    const record = await api("review", selection());
    if (id !== request) return;
    data = record;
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
    "<p>Each row shows the prior and revised byte ranges. The end offset is excluded.</p>" +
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
      btn("proof", "Inspect " + e.name + " ↗", "link", e.name),
    ]),
  );
  return (
    `<div class="stats">${stats}</div><div class="split">${trend()}<section class="card pad">${summary}</section></div>` +
    card("Revision details", detail, "Network " + badge(r.status))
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
function scaleEvidence(report) {
  const rows = report.cases.map((c, i) => [
    i ? "Bridged" : "Sparse",
    fmt(c.edges),
    fmt(c.components),
    fmt(c.solved),
    fmt(c.held),
    c.held ? badge("hold") : badge("solved"),
  ]);
  const labels = {
    code: "Identifier",
    title: "Normalized title",
    parent: "Parent only",
    tfidf: "TF-IDF",
    token: "Token overlap",
    edit: "Edit similarity",
    blend: "Weighted blend",
  };
  return (
    card(
      "Classification scale",
      `<div id="scale-results">${table(["Graph", "Edges", "Components", "Solved", "Held", "Status"], rows)}</div>` +
        pad(
          `<strong>${report.cases[1].held ? "Entire component held" : "All components solved"}</strong><p>Both synthetic graphs have ${fmt(report.cases[0].old)} old and ${fmt(report.cases[0].new)} new categories. Adding ${fmt(report.cases[1].edges - report.cases[0].edges)} bridges joins the groups. Above 80 edges or 24 categories per side, the solver withholds the whole component. Solved counts include alternatives.</p>`,
        ),
      badge("synthetic"),
    ) +
    card(
      "Lumen controls",
      `<div id="control-results">${table(
        ["Control", "Correct", "Wrong", "Uncovered", "Tied edges"],
        Object.entries(report.controls).map(([name, r]) => [
          esc(labels[name] ?? name),
          fmt(r.hits),
          fmt(r.miss),
          fmt(r.uncovered),
          fmt(r.ties),
        ]),
      )}</div>` +
        pad(
          "Fictional links only. Ties count competing edges. No external classification data or trained model was used.",
        ),
      btn("nav", "Inspect links", "link", 10),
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
                  d.source === "eurostat" ? esc(d.edition) : "E" + Number(d.edition),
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
    case 8:
      return (
        card(
          bench ? "Local performance · 30 warmed runs" : "Local performance",
          bench
            ? table(
                ["Workload", "Median", "p95", "Maximum"],
                bench.map((r) => [esc(r.name), ...[r.p50, r.p95, r.max].map((n) => n.toFixed(3) + " ms")]),
              )
            : pad("No measurements in this session. Run 30 warmed observations per workload."),
          btn("measure", "Run benchmark", "primary"),
        ) + (bench ? scaleEvidence(bench.at(-1).classification) : "")
      );
  }
}
function vintagePlot(rows) {
  const values = rows
    .flatMap((r) => [r.before, r.after])
    .filter((x) => x != null)
    .map(Number);
  if (!values.length) return pad("No observed values.");
  const min = Math.min(...values),
    max = Math.max(...values);
  const x = (i) => 85 + (i * 620) / (rows.length - 1),
    y = (v) => 184 - (146 * (Number(v) - min)) / (max - min || 1);
  const tick = (v) =>
    `<text class="axis" x="76" text-anchor="end" y="${y(v) + 4}">${fmt(v / 1000)}</text><path stroke="#e2e9f1" d="M85 ${y(v)}H710"/>`;
  const track = (key, color) =>
    rows
      .map((r, i) => {
        if (r[key] == null) return "";
        const path =
          i && rows[i - 1][key] != null
            ? `<path d="M${x(i - 1)} ${y(rows[i - 1][key])} L${x(i)} ${y(r[key])}" stroke="${color}" stroke-width="${key === "after" ? 2 : 5}"/>`
            : "";
        return (
          path +
          `<circle cx="${x(i)}" cy="${y(r[key])}" r="${key === "after" ? 3 : 5}" fill="${color}"><title>${esc(r.quarter)} · ${esc(r[key])} million euro</title></circle>`
        );
      })
      .join("");
  return `<div class="pad"><div class="legend"><span><i class="dot"></i>Earlier</span><span><i class="dot new"></i>Later</span>€ billion · 2005 volumes</div>
 <svg viewBox="0 0 740 226" role="img" aria-label="Quarterly GDP in billions of euro. Coincident lines indicate equal values. Exact values follow in the table.">
 ${[0, 0.25, 0.5, 0.75, 1].map((f) => tick(min + f * (max - min))).join("")}
 ${track("before", "#a99ded")}${track("after", "#087967")}
 ${rows.map((r, i) => (i % 4 ? "" : `<text class="axis" x="${x(i)}" y="212" text-anchor="middle">${esc(r.quarter)}</text>`)).join("")}
 </svg><p>Lines overlap where estimates agree. Only quarters shared by both vintages are shown.</p></div>`;
}
function sourceProof(i) {
  const { series: s } = pilot.evidence,
    r = s.rows[i];
  show(
    "Quarter · " + r.quarter,
    line("Match rule", "Exact series and quarter") +
      line("Coordinates", esc([s.geo, s.frequency, s.adjustment, s.unit].join(" · "))) +
      s.dates
        .map(
          (date, j) =>
            `<h3>${esc(date)}</h3>${line("Million euro", esc(j ? r.after : r.before))}${line("Observation flag", esc(r.flags[j] ?? "None reported"))}${line("JSON pointer", esc(r.pointers[j] ?? "Absent"))}${line("Received", esc(s.received[j]))}<code>${esc(s.hashes[j])}</code>`,
        )
        .join("") +
      "<p>SHA-256 covers each original receipt. Coordinate continuity alone cannot prove semantic continuity.</p>",
  );
}
function pilotPanel() {
  const evidence = pilot.evidence;
  if (!evidence)
    return (
      "<h1>Eurostat pilot</h1>" +
      card(
        "Private receipts unavailable",
        pad(
          "The demo is running without the two verified local files. See the private run guide. No observations were fetched.",
        ),
      )
    );
  const { series: s, comparison: c, gate } = evidence;
  const old = pilot.events.find((e) => e.source === "eurostat");
  const filtered = s.rows.map((r, i) => [r, i]).filter(([r]) => !revisions || r.status === "revised");
  const action = old
    ? `<span class="badge ${old.choice === "approve" ? "approve" : "reject"}">${old.choice === "approve" ? "Lineage checked" : "Flagged"}</span>`
    : btn("pilot-review", "Review comparison", "primary");
  return (
    `<div class="row title"><div><h1>EU quarterly GDP</h1><p>Eurostat · ${s.dates.map(esc).join(" → ")} · SCA</p></div><div class="actions">${action}</div></div>
 <div class="stats">${stat("Quarters", fmt(s.rows.length), "Common window")}${stat("Revised", fmt(s.revised), "Exact decimal change")}${stat("Missing", fmt(s.missing), "Either vintage")}${stat("Residuals", fmt(gate.headroom), "After coordinate match")}</div>` +
    `<div class="pilotgrid">${card("Vintage comparison", vintagePlot(s.rows), badge("verified"))}${card("Mapping evidence", pad(line("Pairs checked", fmt(c.candidate_pairs)) + line("Period conflicts", fmt(c.excluded)) + line("Unique matches", fmt(c.controls.coordinate.correct)) + line("ML training", gate.fit_allowed ? "Eligible" : "Blocked") + "<p>One series. Quarter resolves each identity. No independent semantic labels.</p>"))}</div>` +
    card(
      "Published coordinates",
      pad(`<details><summary>Metadata and control results</summary>
 ${line("Geography", esc(s.dimensions[0].geo))}${line("Unit", esc(s.dimensions[0].unit))}${line("Adjustment", esc(s.dimensions[0].s_adj))}${line("Dataset updated", esc(s.updated))}
 ${line("Non-vintage label changes", fmt(s.label_changes.length))}
 ${table(
   ["Control", "Matched", "Held"],
   Object.entries(c.controls).map(([n, m]) => [esc(n), fmt(m.correct), fmt(m.held)]),
 )}
 <p>Without period, the label-only control holds ${fmt(c.without_period.lexical.held)} rows. This is a deliberate ablation. No dependency graph or semantic ground truth is supplied.</p></details>`),
    ) +
    card(
      "GDP · million euro",
      filtered.length
        ? table(
            ["Quarter", "Earlier", "Later", "Difference", "Result"],
            filtered.map(([r, i]) => [
              btn("pilot-proof", r.quarter + " ↗", "link", i),
              esc(r.before ?? "—"),
              esc(r.after ?? "—"),
              esc(r.delta ?? "—"),
              badge(r.status),
            ]),
          )
        : pad("No revised quarters in the common window."),
      btn("pilot-filter", revisions ? "All quarters" : "Revised only"),
    ) +
    `<p class="credit">Source <a href="https://ec.europa.eu/eurostat/databrowser/view/EI_NA_Q_VTG/default/table" rel="noopener noreferrer" target="_blank">Eurostat ei_na_q_vtg</a> · DOI 10.2908/ei_na_q_vtg · accessed 2026-12-16. SeriesWeave filtered and compared these vintages. Eurostat is not responsible for these modifications or conclusions.</p>`
  );
}
let atlas,
  leaf = "05",
  link;
const onMap = (r) => ["tie", "approve", "proposed"].includes(r.state);
const settled = (r) => ["approve", "proposed"].includes(r.state);

function reversal(r) {
  if (r.state === "approve" || r.state === "reject") return "Fixed by a reviewer for this session.";
  if (r.loss == null) return "Blocked by a confirmed link or capacity limit.";
  if (r.loss === 0) return "Either choice preserves the best total score. The solver abstains.";
  return `${r.state === "proposed" ? "Removing" : "Requiring"} this link would reduce the best total by ${fmt(r.loss)} points.`;
}

function incoming(code) {
  const target = atlas.new.find((n) => n.code === code);
  const links = atlas.rows.filter((r) => r.target === code && onMap(r));
  const count = links.filter(settled).length;
  const heading =
    count > 1
      ? "Merge proposal"
      : links.some((r) => r.state === "tie")
        ? "Ambiguous destination"
        : count === 1
          ? "Single incoming link"
          : "No incoming proposal";
  show(
    code + " · " + target.title,
    `<p class="rankhead"><strong>${heading}</strong> · Edition 2</p>` +
      line("Parent", esc(atlas.new.find((n) => n.code === target.parent).title)) +
      line("Link limit", fmt(target.capacity)) +
      (links
        .map((r) =>
          line(
            r.source + " · " + atlas.old.find((n) => n.code === r.source).title,
            badge(r.state) + btn("leaf", "Show source " + r.source, "link", r.source),
          ),
        )
        .join("") ||
        "<p>No source currently points here. A missing proposal cannot establish a new category.</p>") +
      "<p>Dashed links are alternatives. Only solid links count toward a proposed merge.</p>",
  );
}

function register() {
  const a = atlas,
    old = a.old.filter((n) => n.parent),
    next = a.new.filter((n) => n.parent);
  const current = old.find((n) => n.code === leaf),
    choices = a.rows.filter((r) => r.source === leaf);
  const visible = a.rows.filter(onMap);
  const count = (field) =>
    new Set(
      visible
        .filter(settled)
        .map((r) => r[field])
        .filter((v, i, all) => all.indexOf(v) !== i),
    ).size;
  const held = choices.some((r) => r.state === "tie"),
    active = choices.filter(settled);
  const summary = held
    ? "Review required · equal optima"
    : active.length > 1
      ? "Split proposal"
      : active.length === 0
        ? "No selected link"
        : active[0].state === "approve"
          ? "Reviewer confirmed"
          : "Proposed link";
  const paths = visible
    .map((r) => {
      const y = old.findIndex((n) => n.code === r.source) * 48 + 24;
      const z = next.findIndex((n) => n.code === r.target) * 48 + 24;
      return `<path class="${esc(r.state)} ${r.source === leaf ? "traced" : ""}" d="M0 ${y} C52 ${y} 48 ${z} 100 ${z}"/>`;
    })
    .join("");
  const replay = a.latest !== a.revision;
  const tree = (nodes) =>
    nodes
      .filter((n) => !n.parent)
      .map(
        (g) =>
          `<li>${esc(g.title)}<ul>${nodes
            .filter((n) => n.parent === g.code)
            .map((n) => `<li>${esc(n.code)} · ${esc(n.title)} (≤${Number(n.capacity)})</li>`)
            .join("")}</ul></li>`,
      )
      .join("");
  const map = `<div class="maplabels"><span>Edition 1 · Sources</span><span>Edition 2 · Destinations</span></div>
 <div class="weave"><div>${old.map((n) => `<button type="button" data-act="leaf" data-value="${esc(n.code)}" aria-pressed="${n.code === leaf}" class="${n.code === leaf ? "primary" : ""}">${esc(n.code + " " + n.title)}</button>`).join("")}</div>
 <svg viewBox="0 0 100 ${next.length * 48}" preserveAspectRatio="none" role="img" aria-label="Solid proposals and approvals, dashed ties">${paths}</svg>
 <div>${next.map((n) => btn("incoming", n.code + " " + n.title, visible.some((r) => r.target === n.code && r.source === leaf) ? "trace" : "", n.code)).join("")}</div></div>
 <div class="mapkey"><span>Proposal</span><span>Equal alternatives</span><span>Approved</span></div>
 <p class="help">Choose a source to rank its links or a destination to see its incoming sources.</p>`;
  const ranks = choices
    .map(
      (
        r,
      ) => `<div class="rank"><div class="row"><b>${esc(next.find((n) => n.code === r.target).title)}</b>${badge(r.state)}</div>
 <div class="row"><span>${fmt(r.scores.blend)} bp · ${r.loss === null ? "Fixed or blocked" : "Δ " + fmt(r.loss)}</span>${btn("inspect", "Inspect " + r.target, "link", r.id)}</div></div>`,
    )
    .join("");
  return (
    `<div class="row title"><div><h1>Lumen craft register</h1><p>Synthetic classification · Deterministic matching</p></div>
 <div class="actions">${badge((replay ? "Read-only replay · " : "Revision ") + a.revision)}${a.revision ? btn("prefix", "Previous step", "", a.revision - 1) : ""}${replay ? btn("prefix", "Next step", "", a.revision + 1) : ""}${a.latest ? btn("prefix", replay ? "Latest graph" : "Original graph", "", replay ? a.latest : 0) : ""}</div></div>` +
    `<div class="mapstats">${[
      ["split source", count("source")],
      ["merged destination", count("target")],
      ["tied link", visible.filter((r) => r.state === "tie").length],
      ["unmatched source", old.filter((n) => !visible.some((r) => r.source === n.code)).length],
    ]
      .map(([key, v]) => `<div><strong>${fmt(v)}</strong> ${key}${v === 1 ? "" : "s"}</div>`)
      .join("")}</div>` +
    `<div class="split">${card("Correspondence graph", map, btn("nav", "Log & recovery", "link", 6))}
 ${card("Ranked links", `<div class="rankhead ${held ? "uncertain" : ""}" role="status">${esc(leaf)} · ${esc(current.title)}<br><strong>${summary}</strong></div>` + (ranks || pad("No compatible candidates.")))}</div>` +
    card(
      "Hierarchy & evidence",
      pad(`<details><summary>Explore both trees and link limits</summary><div class="trees"><div>Edition 1<ul>${tree(a.old)}</ul></div><div>Edition 2<ul>${tree(a.new)}</ul></div></div></details>
 <p>${esc(a.version)} · compatible parent groups · cut ${fmt(a.cut)} bp · objective ${fmt(a.value)} bp</p>
 <p>Δ measures the cost of reversing a choice. A tie costs zero. Scores use basis points (bp) and carry no probability estimate.</p>
 <p>Snapshot SHA-256</p><code>${esc(a.view)}</code>`),
    )
  );
}
function inspect(id) {
  const r = atlas.rows.find((x) => x.id === id);
  const desc = (list, k) => {
    const n = list.find((x) => x.code === k);
    return esc(n.title + " · " + (n.note || "No extra note"));
  };
  link = id;
  const editable = atlas.latest === atlas.revision && ["proposed", "tie", "alternative"].includes(r.state);
  show(
    "Link " + r.source + " → " + r.target,
    line("Original", desc(atlas.old, r.source)) +
      line("Revised", desc(atlas.new, r.target)) +
      Object.entries(r.scores)
        .map(([k, v]) => line(k, fmt(v) + " bp"))
        .join("") +
      `<p class="holdnote">${esc(reversal(r))}</p>` +
      "<p>Blend uses 45% token overlap, 35% TF-IDF and 20% edit similarity. Tool notes are reviewer-only. A decision fixes this pair for the session.</p>",
    editable
      ? btn("align", "Reject link", "deny", "reject") + btn("align", "Approve link", "primary", "approve")
      : "",
  );
}
function render() {
  if (section === 10) {
    box.innerHTML = register();
    return;
  }
  if (section === 9) {
    box.innerHTML = pilotPanel();
    return;
  }
  if (section === 8) {
    box.innerHTML =
      `<div class="row title"><div><h1>Benchmarks</h1><p>Local measurements · Fixed fictional workloads</p></div></div>` +
      page();
    return;
  }
  if (section === 7) {
    box.innerHTML =
      `<div class="row title"><div><h1>Model lab</h1><p>Historical experiments · Synthetic evaluations only</p></div>${badge("disabled")}</div>` +
      lab();
    return;
  }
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
    box.focus();
  }
  if (act === "reload") {
    await load();
    box.focus();
  }
  if (act === "pilot-proof") sourceProof(Number(value));
  if (act === "pilot-filter") {
    revisions = !revisions;
    render();
    $('[data-act="pilot-filter"]').focus();
  }
  if (act === "pilot-review")
    show(
      "Review comparison",
      "<p>Record a session-only lineage check or flag inconsistent evidence. This cannot publish, train a model or establish independent validation.</p>",
      btn("pilot-save", "Flag inconsistency", "deny", "reject") +
        btn("pilot-save", "Confirm lineage", "primary", "approve"),
    );
  if (act === "leaf") {
    if (modal.open) modal.close();
    leaf = value;
    render();
    $(".weave .primary").focus();
  }
  if (act === "incoming") incoming(value);
  if (act === "inspect") inspect(value);
  if (act === "prefix") {
    await load(Number(value));
    box.focus();
  }
  if (!["align", "commit", "recover", "measure", "pilot-save"].includes(act)) return;
  busy = true;
  for (const field of document.querySelectorAll(".filters select")) field.disabled = true;
  button.disabled = true;
  if (modal.open) modal.close();
  message.textContent = act === "measure" ? "Measuring local workloads…" : "Working…";
  box.setAttribute("aria-busy", "true");
  try {
    if (act === "align") {
      await api("decision", {
        source: "lumen",
        edition: 2,
        scope: link,
        choice: value,
        op: crypto.randomUUID(),
        revision: atlas.revision,
        feedback: {
          version: 1,
          view: atlas.view,
          reason: value === "approve" ? "identity" : "inconsistent",
        },
      });
      await load();
      box.focus();
    } else if (act === "pilot-save") {
      await api("decision", {
        source: "eurostat",
        edition: pilot.evidence.series.dates[1],
        scope: "edition",
        choice: value,
        op: crypto.randomUUID(),
        revision: pilot.events.length,
        feedback: {
          version: 1,
          reason: value === "approve" ? "lineage" : "inconsistent",
          view: pilot.evidence.sha,
        },
      });
      await load();
      box.focus();
    } else if (act === "commit") {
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
      box.focus();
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
    box.setAttribute("aria-busy", "false");
    for (const field of document.querySelectorAll(".filters select")) field.disabled = false;
    button.disabled = false;
  }
});
load();
