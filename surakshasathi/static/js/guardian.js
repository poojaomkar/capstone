/* SurakshaSathi - family (guardian) page */
(function () {
  "use strict";
  var t = function (k, v) { return I18N.t(k, v); };
  var $ = function (id) { return document.getElementById(id); };
  var NS = "http://www.w3.org/2000/svg";
  var CKEY = "suraksha.guardian.code";
  var code = "", level = "", lastData = null;

  function h(tag, attrs, kids) {
    var el = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) {
      if (k === "class") el.className = attrs[k]; else if (k === "text") el.textContent = attrs[k]; else el.setAttribute(k, attrs[k]);
    });
    (kids || []).forEach(function (c) { if (c) el.appendChild(typeof c === "string" ? document.createTextNode(c) : c); });
    return el;
  }
  function se(tag, attrs) {
    var el = document.createElementNS(NS, tag);
    Object.keys(attrs || {}).forEach(function (k) { el.setAttribute(k, attrs[k]); });
    return el;
  }
  function fmtDate(iso) {
    var d = new Date(iso);
    return isNaN(d) ? iso : d.toLocaleString(I18N.lang === "en" ? "en-IN" : I18N.lang + "-IN", { day: "numeric", month: "short", hour: "numeric", minute: "2-digit" });
  }

  function load() {
    var url = "/api/guardian/summary?code=" + encodeURIComponent(code) + (level ? "&level=" + level : "");
    return fetch(url).then(function (r) {
      return r.json().then(function (j) { if (!r.ok) throw new Error(j.error || "error"); return j; });
    });
  }

  function open(c) {
    code = c.trim().toUpperCase();
    var err = $("g-err"); err.hidden = true;
    load().then(function (d) {
      try { localStorage.setItem(CKEY, code); } catch (e) { /* ignore */ }
      $("g-login").hidden = true; $("g-dash").hidden = false;
      render(d);
    }).catch(function () {
      err.textContent = t("g.err"); err.hidden = false;
      try { localStorage.removeItem(CKEY); } catch (e) { /* ignore */ }
    });
  }

  function chart(series) {
    var W = 640, H = 170, pad = { l: 26, r: 4, t: 8, b: 22 };
    var max = Math.max(3, Math.max.apply(null, series.map(function (s) { return s.safe + s.doubtful + s.scam; })));
    var bw = (W - pad.l - pad.r) / series.length;
    var s = se("svg", { viewBox: "0 0 " + W + " " + H, role: "img", "aria-label": t("g.chart"), class: "chart-svg", preserveAspectRatio: "xMidYMid meet" });
    [0, Math.ceil(max / 2), max].forEach(function (v) {
      var y = pad.t + (H - pad.t - pad.b) * (1 - v / max);
      s.appendChild(se("line", { x1: pad.l, x2: W - pad.r, y1: y, y2: y, class: "grid" }));
      var tx = se("text", { x: pad.l - 6, y: y + 4, class: "axis", "text-anchor": "end" }); tx.textContent = v; s.appendChild(tx);
    });
    series.forEach(function (d, i) {
      var x = pad.l + i * bw + bw * 0.18, w = bw * 0.64, yb = H - pad.b;
      ["safe", "doubtful", "scam"].forEach(function (k) {
        if (!d[k]) return;
        var hh = (H - pad.t - pad.b) * d[k] / max;
        yb -= hh;
        var r = se("rect", { x: x, y: yb, width: w, height: hh, class: "bar b-" + k, rx: 2 });
        var ti = se("title"); ti.textContent = d.date + ": " + t("g." + k) + " " + d[k]; r.appendChild(ti);
        s.appendChild(r);
      });
      if (i % 2 === 0 || series.length < 8) {
        var lab = se("text", { x: x + w / 2, y: H - 6, class: "axis", "text-anchor": "middle" });
        lab.textContent = d.date.slice(8) + "/" + d.date.slice(5, 7); s.appendChild(lab);
      }
    });
    return s;
  }

  function render(d) {
    lastData = d;
    $("g-hello").textContent = t("g.hello", { name: d.senior.name });
    $("g-since").textContent = t("g.since", { date: new Date(d.senior.since).toLocaleDateString(I18N.lang === "en" ? "en-IN" : I18N.lang + "-IN", { day: "numeric", month: "long", year: "numeric" }) });
    ["scam", "doubtful", "safe"].forEach(function (k) { $("t-" + k).textContent = d.stats.totals[k]; });

    var c = $("chart"); c.textContent = ""; c.appendChild(chart(d.stats.series));
    var lg = $("legend"); lg.textContent = "";
    ["scam", "doubtful", "safe"].forEach(function (k) { lg.appendChild(h("li", { class: "lg-" + k }, [h("i", { class: "sw sw-" + k }), t("g." + k)])); });

    var tops = d.stats.top_categories || [];
    $("top-block").hidden = !tops.length;
    var tl = $("top-list"); tl.textContent = "";
    var tmax = tops.length ? tops[0].count : 1;
    tops.forEach(function (x) {
      var bar = h("span", { class: "tbar" }); bar.style.width = Math.round(100 * x.count / tmax) + "%";
      tl.appendChild(h("li", {}, [h("span", { class: "tname", text: x.category }), h("span", { class: "ttrack" }, [bar]), h("strong", { text: String(x.count) })]));
    });

    var ul = $("checks"); ul.textContent = "";
    d.checks.forEach(function (ck) {
      var meta = [fmtDate(ck.created_at), t("g.kind." + ck.kind)];
      var li = h("li", { class: "ck lvl-" + ck.level }, [
        h("div", { class: "ck-top" }, [
          h("span", { class: "pill lvl-" + ck.level, text: t("g." + ck.level) }),
          ck.category ? h("strong", { class: "ck-cat", text: ck.category }) : null,
          ck.alerted ? h("span", { class: "ck-alert", text: t("g.alerted") }) : null
        ]),
        h("p", { class: "ck-text", text: ck.excerpt }),
        h("p", { class: "ck-meta muted", text: meta.join("  -  ") })
      ]);
      ul.appendChild(li);
    });
    var empty = $("empty");
    empty.hidden = d.checks.length > 0;
    empty.textContent = t("g.empty", { name: d.senior.name });

    var al = $("alerts"); al.textContent = "";
    d.alerts.forEach(function (a) {
      var chText = a.status === "failed" ? t("g.failed") : t("g.ch." + a.channel);
      al.appendChild(h("li", { class: "al" }, [h("p", { class: "al-msg", text: a.message }), h("p", { class: "muted", text: fmtDate(a.created_at) + "  -  " + chText })]));
    });
    $("no-alerts").hidden = d.alerts.length > 0;
    $("g-updated").textContent = t("g.updated", { time: new Date().toLocaleTimeString(I18N.lang === "en" ? "en-IN" : I18N.lang + "-IN", { hour: "numeric", minute: "2-digit" }) });
  }

  function refresh() { load().then(render).catch(function () { /* keep old data */ }); }

  $("g-open").addEventListener("click", function () { open($("g-code").value); });
  $("g-code").addEventListener("keydown", function (e) { if (e.key === "Enter") open(this.value); });
  $("g-refresh").addEventListener("click", refresh);
  document.querySelectorAll(".filters .chip").forEach(function (b) {
    b.addEventListener("click", function () {
      level = b.getAttribute("data-level");
      document.querySelectorAll(".filters .chip").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      refresh();
    });
  });
  document.querySelectorAll(".lang-btn").forEach(function (b) { b.addEventListener("click", function () { I18N.set(b.getAttribute("data-lang")); }); });
  document.addEventListener("langchange", function () { if (lastData) render(lastData); });
  setInterval(function () { if (!$("g-dash").hidden && !document.hidden) refresh(); }, 30000);

  I18N.apply();
  var q = new URLSearchParams(location.search).get("code");
  var saved = null;
  try { saved = localStorage.getItem(CKEY); } catch (e) { /* ignore */ }
  if (q || saved) { $("g-code").value = q || saved; open(q || saved); }
})();
