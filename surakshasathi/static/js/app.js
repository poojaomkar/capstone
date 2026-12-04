/* SurakshaSathi - senior app */
(function () {
  "use strict";
  var t = function (k, v) { return I18N.t(k, v); };
  var $ = function (id) { return document.getElementById(id); };

  // ------------------------------------------------------------------ helpers
  function h(tag, attrs, kids) {
    var el = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) {
      if (k === "class") el.className = attrs[k];
      else if (k === "text") el.textContent = attrs[k];
      else el.setAttribute(k, attrs[k]);
    });
    (kids || []).forEach(function (c) { if (c) el.appendChild(typeof c === "string" ? document.createTextNode(c) : c); });
    return el;
  }
  function svg(markup) { var d = document.createElement("div"); d.innerHTML = markup; return d.firstChild; }

  var ICONS = {
    safe: '<svg viewBox="0 0 48 48" width="56" height="56" aria-hidden="true"><circle cx="24" cy="24" r="21" fill="none" stroke="currentColor" stroke-width="4"/><path d="m14 25 7 7 13-15" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    doubtful: '<svg viewBox="0 0 48 48" width="56" height="56" aria-hidden="true"><path d="M24 5 3 42h42z" fill="none" stroke="currentColor" stroke-width="4" stroke-linejoin="round"/><path d="M24 18v12" stroke="currentColor" stroke-width="5" stroke-linecap="round"/><circle cx="24" cy="36" r="2.800" fill="currentColor"/></svg>',
    scam: '<svg viewBox="0 0 48 48" width="56" height="56" aria-hidden="true"><path d="M16 3h16l13 13v16L32 45H16L3 32V16z" fill="none" stroke="currentColor" stroke-width="4" stroke-linejoin="round"/><path d="m17 17 14 14M31 17 17 31" stroke="currentColor" stroke-width="5" stroke-linecap="round"/></svg>',
    unknown: '<svg viewBox="0 0 48 48" width="56" height="56" aria-hidden="true"><circle cx="24" cy="24" r="21" fill="none" stroke="currentColor" stroke-width="4"/><path d="M18 19a6 6 0 1 1 8 5.600c-1.600.8-2 1.800-2 3.400" fill="none" stroke="currentColor" stroke-width="4.500" stroke-linecap="round"/><circle cx="24" cy="35" r="2.800" fill="currentColor"/></svg>'
  };

  // ------------------------------------------------------------------ profile
  var PKEY = "suraksha.profile";
  function getProfile() { try { return JSON.parse(localStorage.getItem(PKEY) || "null"); } catch (e) { return null; } }
  function setProfile(p) { try { if (p) localStorage.setItem(PKEY, JSON.stringify(p)); else localStorage.removeItem(PKEY); } catch (e) { /* ignore */ } }
  var memProfile = null;   // used if storage is blocked
  function profile() { return getProfile() || memProfile; }

  function api(path, body) {
    var headers = { "Content-Type": "application/json" };
    var p = profile();
    if (p && p.token) headers["X-Profile-Token"] = p.token;
    var opts = body === undefined ? { headers: headers } : { method: "POST", headers: headers, body: JSON.stringify(body) };
    return fetch(path, opts).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (j) {
        if (!r.ok) { var e = new Error(j.error || "error"); e.server = j.error; throw e; }
        return j;
      });
    });
  }

  // --------------------------------------------------------------------- tabs
  var tabs = document.querySelectorAll(".tab");
  function showTab(name) {
    ["check", "lookup", "learn", "family"].forEach(function (n) { $("tab-" + n).hidden = n !== name; });
    tabs.forEach(function (b) {
      if (b.getAttribute("data-tab") === name) b.setAttribute("aria-current", "page"); else b.removeAttribute("aria-current");
    });
    if (name === "learn") loadCards();
    if (name === "family") renderFamily();
    window.scrollTo(0, 0);
  }
  tabs.forEach(function (b) { b.addEventListener("click", function () { showTab(b.getAttribute("data-tab")); }); });
  document.querySelectorAll(".lang-btn").forEach(function (b) {
    b.addEventListener("click", function () { I18N.set(b.getAttribute("data-lang")); });
  });

  // ----------------------------------------------------------------- examples
  function renderExamples() {
    var box = $("examples");
    box.textContent = "";
    I18N.examples().forEach(function (ex) {
      var b = h("button", { type: "button", class: "chip", text: ex.label });
      b.addEventListener("click", function () {
        $("msg").value = ex.text; $("msg").focus(); $("result").hidden = true;
      });
      box.appendChild(b);
    });
  }

  // --------------------------------------------------------------- check flow
  var lastEntities = null;

  function meter(pct, level) {
    var word = pct >= 65 ? t("result.high") : pct >= 35 ? t("result.mid") : t("result.low");
    var fill = h("span", { class: "meter-fill" });
    fill.style.width = Math.max(pct, 3) + "%";
    return h("div", { class: "meter" }, [
      h("div", { class: "meter-head" }, [h("span", { text: t("result.risk") }), h("strong", { text: pct + "%  -  " + word })]),
      h("div", { class: "meter-track", role: "img", "aria-label": t("result.risk") + " " + pct + "%" }, [fill])
    ]);
  }

  function linkBlock(links) {
    if (!links || !links.length) return null;
    var ul = h("ul", { class: "links" });
    links.forEach(function (l) {
      var li = h("li", { class: "link lvl-" + l.level }, [
        h("p", { class: "link-url", text: l.url }),
        h("p", { class: "link-verdict", text: l.official ? t("result.official") : l.verdict })
      ]);
      if (!l.official && l.flag_texts && l.flag_texts.length) {
        li.appendChild(h("ul", { class: "flags" }, l.flag_texts.map(function (f) { return h("li", { text: f }); })));
      }
      ul.appendChild(li);
    });
    return h("section", { class: "block" }, [h("h3", { text: t("result.links") }), ul]);
  }

  function renderResult(r, original) {
    var box = $("result");
    box.textContent = "";
    box.className = "result lvl-" + r.level;

    var head = h("div", { class: "verdict" }, [
      svg(ICONS[r.level]),
      h("div", {}, [h("h2", { text: r.headline }), h("p", { text: r.summary })])
    ]);
    box.appendChild(head);
    box.appendChild(meter(r.percent, r.level));

    if (r.category) box.appendChild(h("p", { class: "category" }, [h("span", { text: t("result.type") + ": " }), h("strong", { text: r.category })]));

    if (r.reasons.length) {
      box.appendChild(h("section", { class: "block" }, [
        h("h3", { text: t("result.why") }),
        h("ul", { class: "reasons" }, r.reasons.map(function (x) { return h("li", { text: x.text }); }))
      ]));
    }
    var lb = linkBlock(r.links);
    if (lb) box.appendChild(lb);

    box.appendChild(h("section", { class: "block" }, [
      h("h3", { text: t("result.todo") }),
      h("ol", { class: "steps" }, r.advice.map(function (x) { return h("li", { text: x }); }))
    ]));

    var p = profile();
    if (r.guardian_alert) {
      var key = r.guardian_alert.status === "sent" ? "result.alerted" : "result.alerted_log";
      box.appendChild(h("p", { class: "notice", role: "status", text: t(key, { name: r.guardian_alert.guardian_name }) }));
    } else if (!p && r.level !== "safe") {
      box.appendChild(h("p", { class: "notice soft", text: t("result.nofamily") }));
    }

    if (r.level !== "safe") {
      box.appendChild(h("p", { class: "helpline-inline" }, [h("a", { href: "tel:1930", text: t("result.helpline") })]));
    }

    var actions = h("div", { class: "actions" });
    if (r.level !== "safe") {
      var rep = h("button", { type: "button", class: "btn", text: t("result.report") });
      rep.addEventListener("click", function () {
        var ent = r.entities || {}, vals = [].concat(ent.phones || [], ent.upis || [], ent.urls || []);
        if (!vals.length) { rep.textContent = t("result.reported"); rep.disabled = true; return; }
        Promise.all(vals.map(function (v) { return api("/api/report", { value: v }).catch(function () { return null; }); }))
          .then(function () { rep.textContent = t("result.reported"); rep.disabled = true; });
      });
      actions.appendChild(rep);
    }
    var share = h("button", { type: "button", class: "btn", text: t("result.share") });
    share.addEventListener("click", function () {
      var msg = r.headline + "\n\n" + original;
      if (navigator.share) { navigator.share({ text: msg }).catch(function () { /* cancelled */ }); return; }
      (navigator.clipboard ? navigator.clipboard.writeText(msg) : Promise.reject()).then(function () {
        share.textContent = t("result.copied");
      }).catch(function () { /* ignore */ });
    });
    actions.appendChild(share);
    box.appendChild(actions);

    box.hidden = false;
    box.classList.remove("enter"); void box.offsetWidth; box.classList.add("enter");
    box.focus({ preventScroll: true });
    box.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
  }

  var checkBtn = $("btn-check");
  checkBtn.addEventListener("click", function () {
    var text = $("msg").value.trim();
    var note = $("mic-note");
    if (!text) { note.hidden = false; note.textContent = t("check.empty"); note.className = "note warn"; $("msg").focus(); return; }
    note.hidden = true;
    checkBtn.disabled = true;
    checkBtn.firstElementChild.textContent = t("check.checking");
    api("/api/check", { text: text, lang: I18N.lang })
      .then(function (r) { renderResult(r, text); })
      .catch(function (e) {
        var n = $("mic-note"); n.hidden = false; n.className = "note warn"; n.textContent = e.server || t("check.fail");
      })
      .then(function () { checkBtn.disabled = false; checkBtn.firstElementChild.textContent = t("check.go"); });
  });

  $("btn-clear").addEventListener("click", function () { $("msg").value = ""; $("result").hidden = true; $("mic-note").hidden = true; $("msg").focus(); });
  $("btn-paste").addEventListener("click", function () {
    var note = $("mic-note");
    if (!navigator.clipboard || !navigator.clipboard.readText) { note.hidden = false; note.className = "note"; note.textContent = t("check.nopaste"); return; }
    navigator.clipboard.readText().then(function (s) { $("msg").value = s; }).catch(function () {
      note.hidden = false; note.className = "note"; note.textContent = t("check.nopaste");
    });
  });

  // -------------------------------------------------------------------- voice
  var rec = null, micBtn = $("btn-mic");
  function stopMic() { if (rec) { try { rec.stop(); } catch (e) { /* ignore */ } } }
  micBtn.addEventListener("click", function () {
    var note = $("mic-note");
    var SR = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SR) { note.hidden = false; note.className = "note"; note.textContent = t("check.nomic"); return; }
    if (rec) { stopMic(); return; }
    rec = new SR();
    rec.lang = I18N.speechLocale();
    rec.interimResults = true;
    rec.continuous = true;
    var base = $("msg").value ? $("msg").value.replace(/\s*$/, " ") : "";
    rec.onresult = function (ev) {
      var s = "";
      for (var i = 0; i < ev.results.length; i++) s += ev.results[i][0].transcript;
      $("msg").value = base + s;
    };
    rec.onerror = function (ev) {
      if (ev.error === "not-allowed" || ev.error === "service-not-allowed") { note.hidden = false; note.className = "note warn"; note.textContent = t("check.micdenied"); }
    };
    rec.onend = function () {
      rec = null; micBtn.setAttribute("aria-pressed", "false"); micBtn.classList.remove("on");
      micBtn.lastElementChild.textContent = t("check.speak");
      if (note.textContent === t("check.listening")) note.hidden = true;
    };
    micBtn.setAttribute("aria-pressed", "true"); micBtn.classList.add("on");
    micBtn.lastElementChild.textContent = t("check.stop");
    note.hidden = false; note.className = "note"; note.textContent = t("check.listening");
    try { rec.start(); } catch (e) { rec = null; }
  });

  // ------------------------------------------------------------------- lookup
  $("btn-lookup").addEventListener("click", function () {
    var v = $("lookup-input").value.trim(), box = $("lookup-result");
    if (!v) { box.hidden = false; box.className = "result lvl-unknown"; box.textContent = t("lookup.empty"); return; }
    api("/api/lookup", { value: v, lang: I18N.lang }).then(function (r) {
      box.textContent = "";
      box.className = "result compact lvl-" + r.level;
      box.appendChild(h("div", { class: "verdict" }, [
        svg(ICONS[r.level] || ICONS.unknown),
        h("div", {}, [h("p", { class: "kind", text: t("lookup.type." + r.kind) }), h("h2", { text: r.value }), h("p", { text: r.official ? t("result.official") : r.verdict })])
      ]));
      if (r.flag_texts && r.flag_texts.length && !r.official) {
        box.appendChild(h("ul", { class: "reasons" }, r.flag_texts.map(function (f) { return h("li", { text: f }); })));
      }
      var rep = h("button", { type: "button", class: "btn", text: t("lookup.report") });
      rep.addEventListener("click", function () {
        api("/api/report", { value: r.value, kind: r.kind }).then(function () { rep.textContent = t("result.reported"); rep.disabled = true; });
      });
      box.appendChild(h("div", { class: "actions" }, [rep]));
      box.hidden = false; box.classList.remove("enter"); void box.offsetWidth; box.classList.add("enter");
    }).catch(function (e) {
      box.className = "result lvl-unknown"; box.textContent = e.server || t("check.fail"); box.hidden = false;
    });
  });

  // -------------------------------------------------------------------- learn
  var cardsLang = null;
  function loadCards() {
    if (cardsLang === I18N.lang) return;
    api("/api/awareness?lang=" + I18N.lang).then(function (d) {
      var box = $("cards"); box.textContent = "";
      d.cards.forEach(function (c, i) {
        var det = h("details", { class: "card" }, [
          h("summary", { text: c.title }),
          h("div", { class: "card-body" }, [
            h("h3", { text: t("learn.spot") }), h("p", { text: c.spot }),
            h("h3", { text: t("learn.do") }), h("p", { text: c.do })
          ])
        ]);
        if (i === 0) det.open = true;
        box.appendChild(det);
      });
      cardsLang = I18N.lang;
    }).catch(function () { /* offline: leave empty */ });
  }

  // ------------------------------------------------------------------- family
  function renderFamily() {
    var p = profile();
    $("family-form").hidden = !!p;
    $("family-done").hidden = !p;
    if (p) $("pair-code").textContent = p.pair_code;
  }
  $("btn-family").addEventListener("click", function () {
    var err = $("family-err"); err.hidden = true;
    var d = {
      name: $("f-name").value.trim(), guardian_name: $("f-gname").value.trim(),
      guardian_phone: $("f-gphone").value.trim(), guardian_email: $("f-gemail").value.trim(), lang: I18N.lang
    };
    var fail = function (m) { err.textContent = m; err.hidden = false; };
    if (!d.name || !d.guardian_name) return fail(t("family.need"));
    if (!d.guardian_phone && !d.guardian_email) return fail(t("family.contact"));
    api("/api/profile", d).then(function (r) {
      var p = { token: r.token, pair_code: r.pair_code, name: r.name, guardian_name: r.guardian_name };
      memProfile = p; setProfile(p); renderFamily();
    }).catch(function (e) { fail(e.server || t("check.fail")); });
  });
  $("btn-family-reset").addEventListener("click", function () { memProfile = null; setProfile(null); renderFamily(); });

  // --------------------------------------------------------------------- boot
  document.addEventListener("langchange", function () {
    renderExamples(); cardsLang = null;
    if (!$("tab-learn").hidden) loadCards();
    $("btn-check").firstElementChild.textContent = t("check.go");
    $("result").hidden = true; $("lookup-result").hidden = true;
  });
  I18N.apply();
  renderExamples();
})();
