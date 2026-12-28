// Scorecard: the expanded leaderboard table, with sortable columns, filters, 95 % interval
// bars, and a detail row per engine. kurrentpages.org loads this file from /assets/; the
// Hugging Face Space loads a copy (deploy/hf-space/scorecard.js). Keep the two identical.
// Each page styles the classes itself.
(function () {
  "use strict";

  const STRATA = [
    ["suetterlin", "Sütterlin"],
    ["ugly_kurrent", "Difficult Kurrent"],
    ["twentieth_century_kurrent", "20th-c. Kurrent"],
    ["nineteenth_c_civilian", "19th-c. civil records"],
    ["degraded_fraktur", "Degraded Fraktur"],
    ["mixed_print_handwriting", "Print and handwriting"],
    ["table_registry", "Tables and registers"],
    ["tidy_kurrent", "Tidy Kurrent"],
    ["marginalia", "Marginalia"],
    ["latin_cursive_1940s", "Latin cursive, 1940s"],
  ];
  const KINDS = {
    handwriting: "Handwriting model",
    ocr: "Document OCR model",
    vlm: "General VLM",
    print: "Print OCR engine",
  };
  const SIZES = [
    ["small", "Under 2B", (p) => p != null && p < 2e9],
    ["mid", "2B to 10B", (p) => p != null && p >= 2e9 && p <= 1e10],
    ["large", "Over 10B", (p) => p != null && p > 1e10],
  ];
  const ACCESS = [
    ["open", "Open", (a) => a !== "commercial service"],
    ["commercial", "Commercial", (a) => a === "commercial service"],
  ];
  const GROUPS = [
    ["self_reported_rows", "†", "Not ranked: built by the benchmark maintainer", true],
    ["frontier_rows", "‡", "Not ranked: general-purpose frontier models, single dated runs", false],
  ];

  const el = (tag, attrs = {}, ...kids) => {
    const node = document.createElement(tag);
    for (const [key, value] of Object.entries(attrs)) {
      if (value != null && value !== false && value !== "") node.setAttribute(key, value === true ? "" : value);
    }
    for (const kid of kids) if (kid != null) node.append(kid instanceof Node ? kid : document.createTextNode(kid));
    return node;
  };
  const svg = (tag, attrs = {}) => {
    const node = document.createElementNS("http://www.w3.org/2000/svg", tag);
    for (const [key, value] of Object.entries(attrs)) node.setAttribute(key, value);
    return node;
  };
  const fix3 = (x) => (x == null ? "–" : x >= 10 ? x.toFixed(1) : x.toFixed(3));
  const pct = (x) => (x == null ? "–" : Math.round(x * 100) + "%");
  const count = (x) => (x == null ? "–" : String(x));
  const params = (p) => (p == null ? "–" : p >= 1e8 ? (p / 1e9).toFixed(1) + "B" : (p / 1e6).toFixed(1) + "M");

  // [key, header, title, getter, formatter, best ("min", "max", or null), numeric]
  const COLUMNS = [
    ["kind", "Kind", "What the engine was built for", (r) => KINDS[r.kind] ?? r.kind, String, null, false],
    ["params", "Size", "Parameter count of the pinned revision; none for closed services", (r) => r.params, params, null, true],
    ["cer", "CER", "Median normalized character error rate over 53 pages; the bar shows its 95 % interval", (r) => r.overall.cer_norm_median, fix3, "min", true],
    ["micro", "CER micro", "Character errors of all pages over all reference characters; long pages count more", (r) => r.overall.cer_norm_micro, fix3, "min", true],
    ["hard", "Hard-strata CER", "Median CER on the 33 pages of the hard strata", (r) => r.hard_strata?.cer_norm_median, fix3, "min", true],
    ["recall", "Word recall", "Share of the reference words that the output holds, in any order", (r) => r.overall.token_recall_micro, fix3, "max", true],
    ["overx", "Extra words", "Share of the output words that are not in the reference", (r) => r.overall.token_overextraction_micro, fix3, "min", true],
    ["entity", "Entity recall", "Median share of the persons, places, and dates found", (r) => r.overall.entity_recall_median, fix3, "max", true],
    ["seg", "Seg-fail", "Share of pages with a CER above 0.75 or an empty output", (r) => r.overall.seg_fail_rate, pct, "min", true],
    ["loops", "Loop cuts", "Pages whose output ran into a repetition loop at the token limit", (r) => r.loop_guard_pages, count, null, true],
    ["fab", "Fabrication flags", "Pages where long insertions are more than 10 % of the text; not reviewed", (r) => r.fabrication_proxy_unadjudicated?.["pages_above_0.10"], count, null, true],
  ];

  function splitEngine(engine) {
    const cut = engine.indexOf(" (");
    return cut < 0 ? [engine, ""] : [engine.slice(0, cut), engine.slice(cut + 1)];
  }

  function bestValues(rows) {
    const out = {};
    for (const [key, , , get, , dir] of COLUMNS) {
      if (!dir) continue;
      const values = rows.map(get).filter((v) => v != null);
      if (values.length) out[key] = dir === "min" ? Math.min(...values) : Math.max(...values);
    }
    return out;
  }

  function ciBar(row) {
    const ci = row.overall.cer_norm_median_ci95;
    const median = row.overall.cer_norm_median;
    if (!ci) return null;
    const x = (v) => (Math.min(Math.max(v, 0), 1) * 76 + 2).toFixed(1);
    const bar = svg("svg", { class: "ci-bar", viewBox: "0 0 80 10", width: "80", height: "10", "aria-hidden": "true" });
    bar.append(
      svg("line", { class: "ci-axis", x1: "2", x2: "78", y1: "5", y2: "5" }),
      svg("rect", { class: "ci-range", x: x(ci[0]), y: "2", width: Math.max(1, x(ci[1]) - x(ci[0])).toFixed(1), height: "6", rx: "1" }),
      svg("line", { class: "ci-median", x1: x(median), x2: x(median), y1: "0", y2: "10" }),
    );
    return bar;
  }

  function detailRow(row, width, id) {
    const [, detail] = splitEngine(row.engine);
    const o = row.overall;
    const facts = [
      ["Category", row.category],
      ["Access", row.access],
      detail ? ["Model and settings", detail.replace(/^\(|\)$/g, "")] : null,
      ["CER median, 95 % interval", o.cer_norm_median_ci95 ? `${fix3(o.cer_norm_median_ci95[0])} to ${fix3(o.cer_norm_median_ci95[1])}` : "–"],
      ["CER mean", fix3(o.cer_norm_mean)],
      ["CER, diplomatic", fix3(o.cer_dipl_median)],
      ["Word error rate", fix3(o.wer_norm_median)],
      ["Run", row.run_id],
    ].filter(Boolean);
    const strata = el("table", { class: "scorecard-strata" },
      el("thead", {}, el("tr", {},
        el("th", { class: "l", scope: "col" }, "Stratum"),
        el("th", { scope: "col" }, "Pages"),
        el("th", { scope: "col" }, "CER"),
        el("th", { scope: "col" }, "Entity recall"))),
      el("tbody", {}, ...STRATA.map(([key, label]) => {
        const s = row.per_stratum?.[key] ?? {};
        return el("tr", { class: (s.n ?? 0) <= 3 ? "indicative" : "" },
          el("td", { class: "l" }, label), el("td", {}, count(s.n)),
          el("td", {}, fix3(s.cer_norm_median)), el("td", {}, fix3(s.entity_recall_median)));
      })));
    const list = el("dl", { class: "scorecard-facts" }, ...facts.flatMap(([k, v]) => [el("dt", {}, k), el("dd", {}, v)]));
    return el("tr", { class: "scorecard-detail", id, hidden: true },
      el("td", { colspan: String(width) }, el("div", { class: "scorecard-detail-body" }, list, strata)));
  }

  // The settings after "Name (repo, revision), " tell apart rows of one model.
  function settingsOf(detail) {
    const close = detail.lastIndexOf(")");
    return close < 0 ? "" : detail.slice(close + 1).replace(/^,\s*/, "");
  }

  function engineCell(row, mark, detailId) {
    const [name, detail] = splitEngine(row.engine);
    const settings = settingsOf(detail);
    const button = el("button", { type: "button", class: "scorecard-expand", "aria-expanded": "false", "aria-controls": detailId },
      name, mark ? el("span", { class: "scorecard-mark", "aria-label": mark === "†" ? "self-reported" : "frontier reference" }, mark) : null);
    button.addEventListener("click", () => {
      const open = button.getAttribute("aria-expanded") !== "true";
      button.setAttribute("aria-expanded", String(open));
      document.getElementById(detailId).hidden = !open;
    });
    return el("td", { class: "l engine" }, button,
      settings ? el("span", { class: "scorecard-settings" }, settings) : null);
  }

  function render({ table, controls, data, groups = true, filters = true, rowsKey = "rows", ranked = true, idPrefix = "sc" }) {
    const ranks = new Map([...data[rowsKey]].sort((a, b) => a.overall.cer_norm_median - b.overall.cer_norm_median).map((r, i) => [r, i + 1]));
    const sections = [[data[rowsKey], "", null, false]];
    if (groups) for (const [key, mark, label, flagged] of GROUPS) if (data[key]?.length) sections.push([data[key], mark, label, flagged]);
    const best = ranked ? bestValues(data[rowsKey]) : {};
    const state = { sort: "cer", dir: 1, kind: "all", size: "all", access: "all" };
    const width = COLUMNS.length + (ranked ? 2 : 1);

    function keep(row) {
      if (state.kind !== "all" && row.kind !== state.kind) return false;
      const size = SIZES.find(([k]) => k === state.size);
      if (size && !size[2](row.params)) return false;
      const access = ACCESS.find(([k]) => k === state.access);
      if (access && !access[2](row.access)) return false;
      return true;
    }

    function sorted(rows) {
      const col = COLUMNS.find(([k]) => k === state.sort);
      const get = state.sort === "engine" ? (r) => r.engine.toLowerCase() : col[3];
      return [...rows].sort((a, b) => {
        const va = get(a), vb = get(b);
        if (va == null && vb == null) return a.overall.cer_norm_median - b.overall.cer_norm_median;
        if (va == null) return 1;
        if (vb == null) return -1;
        return (va < vb ? -1 : va > vb ? 1 : 0) * state.dir || a.overall.cer_norm_median - b.overall.cer_norm_median;
      });
    }

    function header() {
      const cell = (key, label, title, cls) => {
        const active = state.sort === key;
        const button = el("button", { type: "button", class: "scorecard-sort", title }, label,
          el("span", { class: "scorecard-arrow", "aria-hidden": "true" }, active ? (state.dir > 0 ? "▲" : "▼") : ""));
        button.addEventListener("click", () => {
          // The first select puts the best values on top.
          const best = COLUMNS.find(([k]) => k === key)?.[5];
          state.dir = active ? -state.dir : best === "max" ? -1 : 1;
          state.sort = key;
          draw();
        });
        return el("th", { scope: "col", class: cls, "aria-sort": active ? (state.dir > 0 ? "ascending" : "descending") : "none" }, button);
      };
      return el("thead", {}, el("tr", {},
        ranked ? el("th", { scope: "col", class: "l", title: "Rank by median CER" }, "#") : null,
        cell("engine", "Engine", "Engine name; select a name for its details", "l"),
        ...COLUMNS.map(([key, label, title, , , , numeric]) => cell(key, label, title, key === "cer" ? "ci" : numeric ? "" : "l"))));
    }

    let seq = 0;
    function bodyRows(rows, mark, highlight) {
      const out = [];
      for (const row of sorted(rows.filter(keep))) {
        const detailId = `${idPrefix}-detail-${seq++}`;
        out.push(el("tr", {},
          ranked ? el("td", { class: "l rank" }, mark ? "" : String(ranks.get(row) ?? "")) : null,
          engineCell(row, mark, detailId),
          ...COLUMNS.map(([key, , , get, fmt, , numeric]) => {
            const v = get(row);
            const cls = [numeric ? "" : "l", highlight && v != null && v === best[key] ? "best" : "", key === "cer" ? "ci" : ""].join(" ").trim();
            if (key === "cer") return el("td", { class: cls }, el("span", { class: "ci-cell" }, el("span", { class: "ci-value" }, fmt(v)), ciBar(row)));
            return el("td", { class: cls }, v == null ? "–" : fmt(v));
          })));
        out.push(detailRow(row, width, detailId));
      }
      return out;
    }

    function draw() {
      const bodies = [];
      let shown = 0;
      seq = 0;
      for (const [rows, mark, label, flagged] of sections) {
        const trs = bodyRows(rows, mark, ranked && !mark);
        shown += trs.length;
        if (!trs.length) continue;
        if (!mark) bodies.push(el("tbody", {}, ...trs));
        else bodies.push(el("tbody", { class: flagged ? "flagged" : "" },
          el("tr", { class: "group" + (flagged ? " flagged" : "") }, el("th", { colspan: String(width), scope: "rowgroup" }, label)), ...trs));
      }
      if (!shown) bodies.push(el("tbody", {}, el("tr", {}, el("td", { class: "status", colspan: String(width) }, "No engine matches these filters."))));
      table.replaceChildren(header(), ...bodies);
    }

    function filterGroup(name, label, options) {
      const group = el("div", { class: "scorecard-filter", role: "group", "aria-label": label }, el("span", { class: "scorecard-filter-label" }, label));
      const buttons = [["all", "All"], ...options].map(([value, text]) => {
        const button = el("button", { type: "button", "aria-pressed": String(state[name] === value) }, text);
        button.addEventListener("click", () => {
          state[name] = value;
          for (const b of buttons) b.setAttribute("aria-pressed", String(b === button));
          draw();
        });
        return button;
      });
      group.append(...buttons);
      return group;
    }

    if (controls && filters) {
      controls.replaceChildren(
        filterGroup("kind", "Kind", Object.entries(KINDS)),
        filterGroup("size", "Size", SIZES.map(([k, t]) => [k, t])),
        filterGroup("access", "Access", ACCESS.map(([k, t]) => [k, t])),
      );
    }
    draw();
  }

  window.KurrentScorecard = { render };
})();
