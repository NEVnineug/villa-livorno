/* Villa LIVORNO — site script (no dependencies) */
(function () {
  "use strict";
  document.documentElement.classList.remove("no-js");

  var CONFIG = window.LIVORNO || {};
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ------------------------------------------------------------------
     1. Scene illustrations — layered Carpathian ridges in brand colours.
        Used as art-directed backdrop wherever a photo is not (yet) present.
     ------------------------------------------------------------------ */
  var SCENES = {
    dusk:    { sky: ["#142620", "#3a3a2c", "#a3522f", "#e7a77f"], ridges: ["#6d5a4a", "#4a4a3b", "#2f3c31", "#1c3329", "#0f1d18"], sun: { x: .7, y: .58, r: 60, c: "#f4d2b5" }, trees: true, villa: true, villaX: .62 },
    morning: { sky: ["#b9cbc2", "#dfe3d6", "#f4e2d6", "#f7ead9"], ridges: ["#a9bab0", "#87a093", "#5f7f71", "#3a5b4e", "#1f3a31"], sun: { x: .25, y: .42, r: 46, c: "#fff6e6" }, mist: true, trees: true },
    pool:    { sky: ["#0f1d18", "#1c3329", "#2f5749", "#6f8f82"], ridges: ["#3c5d52", "#2c4a40", "#1f3a31", "#142620"], water: true, stars: true, trees: true },
    sauna:   { sky: ["#1b1310", "#3b2219", "#8f4426", "#dba083"], ridges: ["#5d3524", "#3f261b", "#2a1a14", "#160f0c"], steam: true, trees: true, glow: true },
    chan:    { sky: ["#0c1613", "#142620", "#25443a", "#8f4426"], ridges: ["#2f4a41", "#203a31", "#142620", "#0b1411"], stars: true, steam: true, trees: true, tub: true },
    evening: { sky: ["#0f1d18", "#1c3329", "#3b3a2a", "#b4603a"], ridges: ["#3d4f45", "#2b3d34", "#1c3329", "#0f1d18"], stars: true, trees: true, villa: true, villaX: .74, moon: true },
    winter:  { sky: ["#c9d6e0", "#e4ebee", "#f5f0e6", "#fbf8f2"], ridges: ["#dfe6e9", "#c3d1d3", "#9fb3b3", "#6f8f82", "#2f5749"], sun: { x: .78, y: .36, r: 40, c: "#ffffff" }, snow: true, trees: true },
    forest:  { sky: ["#1f3a31", "#3a5b4e", "#9fb3a8", "#e8e1d2"], ridges: ["#7f998c", "#5b7a6c", "#3a5b4e", "#25443a", "#142620"], mist: true, trees: true, dense: true },
    room:    { interior: true, base: "dusk" },
    roomday: { interior: true, base: "morning" },
    roomwin: { interior: true, base: "winter" },
    table:   { interior: true, base: "evening", warm: true }
  };

  function rng(seed) {
    var s = seed % 2147483647; if (s <= 0) s += 2147483646;
    return function () { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; };
  }

  function ridgePath(W, H, base, amp, rand, rough) {
    var pts = [], n = 28, i, x, y;
    var p1 = rand() * 6, p2 = rand() * 6, p3 = rand() * 6, f1 = 1 + rand() * 1.5, f2 = 3 + rand() * 3, f3 = 7 + rand() * 6;
    for (i = 0; i <= n; i++) {
      x = (i / n) * W;
      var t = i / n * Math.PI * 2;
      y = base - amp * (0.55 * Math.sin(t * f1 + p1) + 0.3 * Math.sin(t * f2 + p2) + rough * 0.15 * Math.sin(t * f3 + p3));
      pts.push([x, y]);
    }
    var d = "M0," + H + " L" + pts[0][0] + "," + pts[0][1].toFixed(1);
    for (i = 1; i < pts.length; i++) {
      var mx = (pts[i - 1][0] + pts[i][0]) / 2, my = (pts[i - 1][1] + pts[i][1]) / 2;
      d += " Q" + pts[i - 1][0].toFixed(1) + "," + pts[i - 1][1].toFixed(1) + " " + mx.toFixed(1) + "," + my.toFixed(1);
    }
    d += " L" + W + "," + pts[n][1].toFixed(1) + " L" + W + "," + H + " Z";
    return { d: d, pts: pts };
  }

  function yAt(pts, x, W) {
    var n = pts.length - 1, f = x / W * n, i = Math.floor(f), t = f - i;
    if (i >= n) return pts[n][1];
    return pts[i][1] * (1 - t) + pts[i + 1][1] * t;
  }

  function trees(pts, W, rand, color, count, size) {
    var out = "", k;
    for (k = 0; k < count; k++) {
      var x = rand() * W, y = yAt(pts, x, W) + 6, h = size * (0.6 + rand() * 0.8), w = h * 0.34;
      out += '<path d="M' + x.toFixed(1) + "," + (y - h).toFixed(1) + " L" + (x + w).toFixed(1) + "," + y.toFixed(1) + " L" + (x - w).toFixed(1) + "," + y.toFixed(1) + 'Z" fill="' + color + '"/>';
    }
    return out;
  }

  function landscape(name, seed, uid) {
    var S = SCENES[name] || SCENES.dusk, W = 1600, H = 1000, rand = rng(seed * 9973 + 17), g = "", i;
    var defs = '<linearGradient id="sky' + uid + '" x1="0" y1="0" x2="0" y2="1">' +
      S.sky.map(function (c, k) { return '<stop offset="' + (k / (S.sky.length - 1)) + '" stop-color="' + c + '"/>'; }).join("") +
      "</linearGradient>" +
      '<radialGradient id="glow' + uid + '"><stop offset="0" stop-color="#ffd9b8" stop-opacity=".9"/><stop offset="1" stop-color="#ffd9b8" stop-opacity="0"/></radialGradient>';
    g += '<rect width="' + W + '" height="' + H + '" fill="url(#sky' + uid + ')"/>';
    if (S.stars) {
      for (i = 0; i < 90; i++) g += '<circle cx="' + (rand() * W).toFixed(0) + '" cy="' + (rand() * H * .45).toFixed(0) + '" r="' + (rand() * 1.4 + .3).toFixed(2) + '" fill="#fbf8f2" opacity="' + (rand() * .6 + .2).toFixed(2) + '"/>';
    }
    if (S.moon) g += '<circle cx="' + (W * .78) + '" cy="' + (H * .2) + '" r="34" fill="#f5f0e6" opacity=".9"/><circle cx="' + (W * .78) + '" cy="' + (H * .2) + '" r="120" fill="url(#glow' + uid + ')" opacity=".25"/>';
    if (S.sun) g += '<circle cx="' + (W * S.sun.x) + '" cy="' + (H * S.sun.y) + '" r="' + (S.sun.r * 4) + '" fill="url(#glow' + uid + ')" opacity=".45"/><circle cx="' + (W * S.sun.x) + '" cy="' + (H * S.sun.y) + '" r="' + S.sun.r + '" fill="' + S.sun.c + '" opacity=".92"/>';
    if (S.glow) g += '<ellipse cx="' + W * .5 + '" cy="' + H * .7 + '" rx="700" ry="260" fill="url(#glow' + uid + ')" opacity=".35"/>';

    var L = S.ridges.length, last = null;
    for (i = 0; i < L; i++) {
      var depth = i / (L - 1);
      var base = H * (0.42 + depth * 0.36) + (S.water ? -40 : 0);
      var amp = H * (0.16 - depth * 0.08);
      var r = ridgePath(W, H, base, amp, rand, 1 - depth * .6);
      g += '<path d="' + r.d + '" fill="' + S.ridges[i] + '"/>';
      if (S.snow && i < 2) {
        g += '<path d="' + r.d + '" fill="#ffffff" opacity="' + (0.55 - i * .2) + '"/>';
      }
      if (S.mist && i < L - 1) g += '<rect y="' + (base - 10) + '" width="' + W + '" height="' + (H - base) + '" fill="' + S.sky[S.sky.length - 1] + '" opacity=".14"/>';
      if (S.trees && i >= L - 2) g += trees(r.pts, W, rand, S.ridges[i], S.dense ? 60 : (i === L - 1 ? 34 : 22), i === L - 1 ? 80 : 46);
      last = r;
    }
    if (S.villa && last) {
      var vx = W * (S.villaX || (0.18 + rand() * 0.12)), vy = yAt(last.pts, vx, W) + 4, s = 1.15;
      var c = S.ridges[L - 1];
      g += '<g transform="translate(' + vx.toFixed(0) + "," + vy.toFixed(0) + ") scale(" + s + ')">' +
        '<path d="M-110,0 L-110,-70 L-40,-120 L30,-70 L30,0Z M30,0 L30,-55 L120,-55 L120,0Z M18,-62 L75,-98 L132,-62Z" fill="' + c + '"/>' +
        '<rect x="-88" y="-55" width="16" height="22" fill="#f6c58f" opacity=".9"/><rect x="-60" y="-55" width="16" height="22" fill="#f6c58f" opacity=".75"/><rect x="-32" y="-55" width="16" height="22" fill="#f6c58f" opacity=".9"/>' +
        '<rect x="-88" y="-24" width="16" height="18" fill="#f6c58f" opacity=".55"/><rect x="50" y="-40" width="22" height="18" fill="#f6c58f" opacity=".85"/><rect x="84" y="-40" width="22" height="18" fill="#f6c58f" opacity=".6"/>' +
        '<circle cx="-40" cy="-90" r="7" fill="#f6c58f" opacity=".7"/></g>';
    }
    if (S.water) {
      var wy = H * 0.8;
      g += '<rect y="' + wy + '" width="' + W + '" height="' + (H - wy) + '" fill="#2f5749"/>' +
        '<rect y="' + wy + '" width="' + W + '" height="' + (H - wy) + '" fill="#6fb3a6" opacity=".35"/>' +
        '<rect y="' + (wy - 10) + '" width="' + W + '" height="12" fill="#ebe3d4"/>';
      for (i = 0; i < 26; i++) {
        var rx = rand() * W, ry = wy + 20 + rand() * (H - wy - 30), rw = 40 + rand() * 140;
        g += '<rect x="' + rx.toFixed(0) + '" y="' + ry.toFixed(0) + '" width="' + rw.toFixed(0) + '" height="2" rx="1" fill="#e6f4f0" opacity="' + (rand() * .35 + .15).toFixed(2) + '"/>';
      }
      g += '<ellipse cx="' + W * .62 + '" cy="' + (wy + 70) + '" rx="260" ry="34" fill="url(#glow' + uid + ')" opacity=".35"/>';
    }
    if (S.tub) {
      var tx = W * .62, ty = H * .86;
      g += '<ellipse cx="' + tx + '" cy="' + ty + '" rx="190" ry="44" fill="#3f261b"/><rect x="' + (tx - 190) + '" y="' + ty + '" width="380" height="130" fill="#3f261b"/>' +
        '<ellipse cx="' + tx + '" cy="' + ty + '" rx="172" ry="36" fill="#2f5749"/><ellipse cx="' + tx + '" cy="' + ty + '" rx="172" ry="36" fill="#9fd0c4" opacity=".25"/>' +
        '<rect x="' + (tx - 190) + '" y="' + (ty + 40) + '" width="380" height="6" fill="#160f0c" opacity=".6"/><rect x="' + (tx - 190) + '" y="' + (ty + 90) + '" width="380" height="6" fill="#160f0c" opacity=".6"/>';
    }
    if (S.steam) {
      var sx = S.tub ? W * .62 : W * .5, sy = S.tub ? H * .8 : H * .66;
      for (i = 0; i < 5; i++) {
        var ox = sx + (i - 2) * 55, amp2 = 22 + rand() * 18;
        g += '<path d="M' + ox + "," + sy + " c" + amp2 + ",-60 " + (-amp2) + ",-110 0,-170 s" + (-amp2) + ',-110 0,-170" stroke="#fbf8f2" stroke-width="' + (10 + rand() * 10).toFixed(0) + '" fill="none" stroke-linecap="round" opacity="' + (.08 + rand() * .1).toFixed(2) + '"/>';
      }
    }
    return { defs: defs, body: g };
  }

  function sceneSVG(name, seed) {
    var uid = "s" + Math.random().toString(36).slice(2, 8);
    var S = SCENES[name] || SCENES.dusk;
    if (S.interior) {
      var inner = landscape(S.base, seed, uid);
      var W = 1600, H = 1000;
      var wall = S.warm ? "#3b2219" : "#e7dccb", wall2 = S.warm ? "#2a1a14" : "#d9ccb6", frame = S.warm ? "#5d3524" : "#f5f0e6";
      var ax = W * .5, aw = 520, ah = 720, top = 150;
      var arch = "M" + (ax - aw / 2) + "," + (top + ah) + " L" + (ax - aw / 2) + "," + (top + aw / 2) + " A" + aw / 2 + "," + aw / 2 + " 0 0 1 " + (ax + aw / 2) + "," + (top + aw / 2) + " L" + (ax + aw / 2) + "," + (top + ah) + " Z";
      var body = '<clipPath id="cl' + uid + '"><path d="' + arch + '"/></clipPath>' +
        '<rect width="' + W + '" height="' + H + '" fill="' + wall + '"/>' +
        '<rect y="' + (H * .86) + '" width="' + W + '" height="' + (H * .14) + '" fill="' + wall2 + '"/>' +
        '<g clip-path="url(#cl' + uid + ')">' + inner.body + "</g>" +
        '<path d="' + arch + '" fill="none" stroke="' + frame + '" stroke-width="22"/>' +
        '<line x1="' + ax + '" y1="' + (top + 20) + '" x2="' + ax + '" y2="' + (top + ah) + '" stroke="' + frame + '" stroke-width="10"/>' +
        '<rect x="' + (ax - aw / 2 - 40) + '" y="' + (top + ah) + '" width="' + (aw + 80) + '" height="22" fill="' + frame + '"/>' +
        (S.warm
          ? '<rect x="160" y="' + (H * .7) + '" width="1280" height="26" rx="4" fill="#5d3524"/><circle cx="420" cy="' + (H * .68) + '" r="14" fill="#f6c58f"/><circle cx="1180" cy="' + (H * .68) + '" r="14" fill="#f6c58f"/><ellipse cx="420" cy="' + (H * .62) + '" rx="60" ry="60" fill="url(#glow' + uid + ')" opacity=".6"/><ellipse cx="1180" cy="' + (H * .62) + '" rx="60" ry="60" fill="url(#glow' + uid + ')" opacity=".6"/>'
          : '<rect x="120" y="' + (H * .74) + '" width="560" height="120" rx="10" fill="#f5f0e6"/><rect x="120" y="' + (H * .7) + '" width="560" height="50" rx="12" fill="#ffffff"/><rect x="150" y="' + (H * .66) + '" width="160" height="60" rx="18" fill="#ebe3d4"/><rect x="330" y="' + (H * .66) + '" width="160" height="60" rx="18" fill="#ebe3d4"/>' +
            '<rect x="1060" y="' + (H * .55) + '" width="12" height="' + (H * .31) + '" fill="#857e72"/><path d="M1010,' + (H * .55) + ' L1122,' + (H * .55) + ' L1100,' + (H * .47) + ' L1032,' + (H * .47) + 'Z" fill="#b4603a"/>');
      return '<svg class="scene" viewBox="0 0 ' + W + " " + H + '" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false"><defs>' + inner.defs + "</defs>" + body + "</svg>";
    }
    var L = landscape(name, seed, uid);
    return '<svg class="scene" viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false"><defs>' + L.defs + "</defs>" + L.body + "</svg>";
  }

  function paintScenes(root) {
    (root || document).querySelectorAll(".media[data-scene]").forEach(function (el, idx) {
      if (el.querySelector(":scope > svg.scene")) return;
      var img = el.querySelector(":scope > img");
      if (img && img.complete && img.naturalWidth > 0) return; // real photo already shown
      el.insertAdjacentHTML("afterbegin", sceneSVG(el.getAttribute("data-scene"), parseInt(el.getAttribute("data-seed") || (idx + 3), 10)));
    });
  }
  paintScenes();
  window.LivornoScene = sceneSVG;

  /* ------------------------------------------------------------------
     2. Header: solid on scroll, mobile menu
     ------------------------------------------------------------------ */
  var header = document.querySelector(".site-header");
  var actionBar = document.querySelector(".action-bar");
  var onScroll = function () {
    var y = window.scrollY;
    if (header && !header.classList.contains("site-header--solid")) header.classList.toggle("is-solid", y > 40);
    if (actionBar) actionBar.classList.toggle("is-visible", y > 380);
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  var burger = document.querySelector(".burger");
  var menu = document.getElementById("mobile-menu");
  function setMenu(open) {
    document.body.classList.toggle("menu-open", open);
    burger.setAttribute("aria-expanded", String(open));
    burger.setAttribute("aria-label", open ? "Закрити меню" : "Відкрити меню");
    if (menu) menu.setAttribute("aria-hidden", String(!open));
    if (open && menu) { var first = menu.querySelector("a"); if (first) setTimeout(function () { first.focus(); }, 120); }
  }
  if (burger) {
    burger.addEventListener("click", function () { setMenu(!document.body.classList.contains("menu-open")); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && document.body.classList.contains("menu-open")) { setMenu(false); burger.focus(); } });
    if (menu) menu.addEventListener("click", function (e) { if (e.target.closest("a")) setMenu(false); });
    window.addEventListener("resize", function () { if (window.innerWidth >= 1080 && document.body.classList.contains("menu-open")) setMenu(false); });
  }

  /* ------------------------------------------------------------------
     3. Reveal on scroll
     ------------------------------------------------------------------ */
  var reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !reduceMotion) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("is-in"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("is-in"); });
  }

  /* ------------------------------------------------------------------
     4. Rooms rail controls
     ------------------------------------------------------------------ */
  document.querySelectorAll("[data-rail]").forEach(function (wrap) {
    var rail = wrap.querySelector(".rooms-rail"), prev = wrap.querySelector("[data-prev]"), next = wrap.querySelector("[data-next]");
    if (!rail || !prev || !next) return;
    var step = function () { var c = rail.firstElementChild; return c ? c.getBoundingClientRect().width + 20 : 320; };
    prev.addEventListener("click", function () { rail.scrollBy({ left: -step(), behavior: reduceMotion ? "auto" : "smooth" }); });
    next.addEventListener("click", function () { rail.scrollBy({ left: step(), behavior: reduceMotion ? "auto" : "smooth" }); });
    var sync = function () {
      prev.disabled = rail.scrollLeft < 8;
      next.disabled = rail.scrollLeft + rail.clientWidth >= rail.scrollWidth - 8;
    };
    rail.addEventListener("scroll", sync, { passive: true });
    window.addEventListener("resize", sync);
    sync();
  });

  /* ------------------------------------------------------------------
     5. Dates helpers + quick booking widget
     ------------------------------------------------------------------ */
  function iso(d) { var z = new Date(d.getTime() - d.getTimezoneOffset() * 60000); return z.toISOString().slice(0, 10); }
  function addDays(s, n) { var d = new Date(s + "T12:00:00"); d.setDate(d.getDate() + n); return iso(d); }
  var today = iso(new Date());

  function linkDates(inEl, outEl) {
    if (!inEl || !outEl) return;
    inEl.min = today; outEl.min = addDays(today, 1);
    inEl.addEventListener("change", function () {
      if (!inEl.value) return;
      outEl.min = addDays(inEl.value, 1);
      if (!outEl.value || outEl.value <= inEl.value) outEl.value = addDays(inEl.value, 2);
    });
  }

  document.querySelectorAll("form.quickbook").forEach(function (f) {
    linkDates(f.querySelector("[name=checkin]"), f.querySelector("[name=checkout]"));
  });

  /* ------------------------------------------------------------------
     6. Lead forms
     ------------------------------------------------------------------ */
  var PHONE_VIBER = CONFIG.viber || "+380974892020";
  var TELEGRAM = CONFIG.telegram || "VillaLivorno";
  var EMAIL = CONFIG.email || "booking.depart@gmail.com";
  function copyText(t) {
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(t);
    return Promise.reject();
  }

  function fmtDate(s) { if (!s) return ""; var p = s.split("-"); return p[2] + "." + p[1] + "." + p[0]; }

  function prefill(form) {
    var q = new URLSearchParams(window.location.search);
    ["checkin", "checkout", "guests", "room", "topic"].forEach(function (k) {
      var v = q.get(k), el = form.querySelector('[name="' + k + '"]');
      if (!v || !el) return;
      if (el.tagName === "SELECT") {
        var ok = Array.prototype.some.call(el.options, function (o) { return o.value === v; });
        if (ok) el.value = v;
      } else el.value = v;
    });
  }

  function validate(form) {
    var ok = true, firstBad = null;
    form.querySelectorAll("[data-validate]").forEach(function (el) {
      var field = el.closest(".field"), err = field && field.querySelector(".error"), msg = "";
      var v = (el.value || "").trim();
      if (el.required && !v) msg = "Заповніть це поле";
      else if (el.type === "tel" && v && v.replace(/\D/g, "").length < 10) msg = "Вкажіть номер повністю, напр. +380 50 123 45 67";
      else if (el.name === "checkout" && v) {
        var ci = form.querySelector("[name=checkin]");
        if (ci && ci.value && v <= ci.value) msg = "Дата виїзду має бути пізніше заїзду";
      }
      if (field) field.classList.toggle("has-error", !!msg);
      if (err) err.textContent = msg;
      el.setAttribute("aria-invalid", msg ? "true" : "false");
      if (msg) { ok = false; if (!firstBad) firstBad = el; }
    });
    if (firstBad) firstBad.focus();
    return ok;
  }

  function buildMessage(data) {
    var lines = ["Заявка з сайту Villa LIVORNO"];
    if (data.topic) lines.push("Тема: " + data.topic);
    if (data.room) lines.push("Номер: " + data.room);
    if (data.checkin || data.checkout) lines.push("Дати: " + fmtDate(data.checkin) + " — " + fmtDate(data.checkout));
    if (data.guests) lines.push("Гостей: " + data.guests);
    lines.push("Ім'я: " + (data.name || "—"));
    lines.push("Телефон: " + (data.phone || "—"));
    if (data.contact) lines.push("Зручний зв'язок: " + data.contact);
    if (data.comment) lines.push("Коментар: " + data.comment);
    return lines.join("\n");
  }

  document.querySelectorAll("form.lead-form").forEach(function (form) {
    var card = form.closest(".form-card");
    linkDates(form.querySelector("[name=checkin]"), form.querySelector("[name=checkout]"));
    prefill(form);

    form.querySelectorAll("[data-validate]").forEach(function (el) {
      el.addEventListener("blur", function () { if (el.closest(".field").classList.contains("has-error")) validate(form); });
    });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (form.querySelector(".hp input") && form.querySelector(".hp input").value) return; // bot
      if (!validate(form)) return;
      var data = {};
      new FormData(form).forEach(function (v, k) { data[k] = String(v).trim(); });
      delete data.website;
      if (data.phone) {
        var dg = data.phone.replace(/\D/g, "");
        if (dg.indexOf("380380") === 0) dg = dg.slice(3);
        if (dg.length === 10 && dg.charAt(0) === "0") dg = "38" + dg;
        data.phone = (dg.length === 12 ? "+" : "") + dg;
      }
      var msg = buildMessage(data);
      var btn = form.querySelector("[type=submit]");

      var done = function (sentToServer) {
        if (!card) return;
        card.classList.add("is-sent");
        var s = card.querySelector(".summary"); if (s) s.textContent = msg;
        copyText(msg).then(function () { var n = card.querySelector("[data-copied]"); if (n) n.hidden = false; }).catch(function () {});
        var tg = card.querySelector("[data-send=tg]"); if (tg) tg.href = "https://t.me/" + TELEGRAM;
        var mail = card.querySelector("[data-send=mail]"); if (mail) mail.href = "mailto:" + EMAIL + "?subject=" + encodeURIComponent("Заявка на бронювання — Villa LIVORNO") + "&body=" + encodeURIComponent(msg);
        var vb = card.querySelector("[data-send=viber]"); if (vb) vb.href = "viber://chat?number=" + encodeURIComponent(PHONE_VIBER);
        var title = card.querySelector("[data-sent-title]"), text = card.querySelector("[data-sent-text]");
        if (sentToServer) {
          if (title) title.textContent = "Дякуємо! Заявку отримано";
          if (text) text.textContent = "Ми перевіримо наявність номерів на ваші дати та зв'яжемося з вами найближчим часом. Якщо зручніше — напишіть нам у месенджер.";
        }
        var focusEl = card.querySelector(".form-success h3"); if (focusEl) { focusEl.setAttribute("tabindex", "-1"); focusEl.focus(); }
        if (typeof window.gtag === "function") window.gtag("event", "generate_lead", { form: form.getAttribute("data-form") || "lead" });
        (window.dataLayer = window.dataLayer || []).push({ event: "lead_form_submit", form: form.getAttribute("data-form") || "lead" });
        if (window.fbq) window.fbq("track", "Lead");
      };

      if (CONFIG.formEndpoint) {
        btn.disabled = true; btn.setAttribute("aria-busy", "true");
        fetch(CONFIG.formEndpoint, {
          method: "POST", headers: { "Content-Type": "application/json", "Accept": "application/json" },
          body: JSON.stringify(Object.assign({ message: msg, page: location.pathname }, data))
        }).then(function (r) { done(r.ok); }).catch(function () { done(false); })
          .then(function () { btn.disabled = false; btn.removeAttribute("aria-busy"); });
      } else {
        done(false);
      }
    });

    var copy = card && card.querySelector("[data-copy]");
    if (copy) copy.addEventListener("click", function () {
      var t = card.querySelector(".summary").textContent;
      (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(function () {
        copy.textContent = "Скопійовано ✓";
        setTimeout(function () { copy.textContent = "Скопіювати текст заявки"; }, 2200);
      }).catch(function () {});
    });
    var again = card && card.querySelector("[data-again]");
    if (again) again.addEventListener("click", function () { card.classList.remove("is-sent"); form.reset(); });
  });

  // Room / topic buttons that preset the booking form on the same page
  document.querySelectorAll("[data-pick-room]").forEach(function (a) {
    a.addEventListener("click", function () {
      var sel = document.querySelector('form.lead-form [name="room"]');
      if (sel && document.getElementById("booking-form")) sel.value = a.getAttribute("data-pick-room");
    });
  });

  /* ------------------------------------------------------------------
     7. Lightbox (gallery page + room photo sets) and gallery filters
     ------------------------------------------------------------------ */
  var lb = document.querySelector(".lightbox");
  var LB = { list: [], cur: 0 };
  function lbShow(i) {
    if (!LB.list.length) return;
    LB.cur = (i + LB.list.length) % LB.list.length;
    var it = LB.list[LB.cur], stage = lb.querySelector(".lightbox__stage");
    stage.innerHTML = "";
    var img = new Image();
    img.src = it.src; img.alt = it.caption || ""; img.decoding = "async";
    stage.appendChild(img);
    lb.querySelector(".lb-caption").textContent = it.caption || "";
    lb.querySelector(".lb-count").textContent = (LB.cur + 1) + " / " + LB.list.length;
    var nx = LB.list[(LB.cur + 1) % LB.list.length]; if (nx) { var pre = new Image(); pre.src = nx.src; }
  }
  function lbOpen(list, i) {
    if (!lb || typeof lb.showModal !== "function" || !list.length) return;
    LB.list = list; lbShow(i || 0); lb.showModal();
  }
  if (lb) {
    lb.querySelector(".lb-close").addEventListener("click", function () { lb.close(); });
    lb.querySelector(".lb-prev").addEventListener("click", function () { lbShow(LB.cur - 1); });
    lb.querySelector(".lb-next").addEventListener("click", function () { lbShow(LB.cur + 1); });
    lb.addEventListener("click", function (e) { if (e.target === lb || e.target.classList.contains("lightbox__inner")) lb.close(); });
    lb.addEventListener("keydown", function (e) { if (e.key === "ArrowLeft") lbShow(LB.cur - 1); if (e.key === "ArrowRight") lbShow(LB.cur + 1); });
    var sx = null;
    lb.addEventListener("touchstart", function (e) { sx = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener("touchend", function (e) { if (sx === null) return; var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 50) lbShow(LB.cur + (dx < 0 ? 1 : -1)); sx = null; });
  }

  // Photo sets declared as JSON (e.g. all photos of a room)
  document.querySelectorAll("[data-lb-set]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var data = document.getElementById("lb-" + btn.getAttribute("data-lb-set"));
      if (!data) return;
      lbOpen(JSON.parse(data.textContent), parseInt(btn.getAttribute("data-lb-index") || "0", 10));
    });
  });

  var gallery = document.querySelector(".gallery");
  if (gallery) {
    var items = Array.prototype.slice.call(gallery.querySelectorAll(".g-item"));
    var visible = function () { return items.filter(function (it) { return !it.hidden; }); };
    var applyFilter = function (f) {
      document.querySelectorAll(".filter-btn").forEach(function (x) { x.setAttribute("aria-pressed", String(x.getAttribute("data-filter") === f)); });
      items.forEach(function (it) { it.hidden = !(f === "all" || it.getAttribute("data-cat") === f); });
    };
    document.querySelectorAll(".filter-btn").forEach(function (b) {
      b.addEventListener("click", function () { applyFilter(b.getAttribute("data-filter")); });
    });
    var hash = location.hash.replace("#", "");
    if (hash && document.querySelector('.filter-btn[data-filter="' + hash + '"]')) applyFilter(hash);
    items.forEach(function (it) {
      it.addEventListener("click", function () {
        var v = visible();
        lbOpen(v.map(function (x) { return { src: x.getAttribute("data-full"), caption: x.getAttribute("data-caption") }; }), v.indexOf(it));
      });
    });
  }

  /* ------------------------------------------------------------------
     8. Sub-navigation active state (leisure page)
     ------------------------------------------------------------------ */
  var subLinks = document.querySelectorAll(".subnav a[href^='#']");
  if (subLinks.length && "IntersectionObserver" in window) {
    var map = {};
    subLinks.forEach(function (a) { var t = document.querySelector(a.getAttribute("href")); if (t) map[t.id] = a; });
    var so = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          subLinks.forEach(function (a) { a.classList.remove("is-active"); });
          var a = map[en.target.id]; if (a) { a.classList.add("is-active"); a.scrollIntoView({ block: "nearest", inline: "nearest" }); }
        }
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    Object.keys(map).forEach(function (id) { so.observe(document.getElementById(id)); });
  }

  /* ------------------------------------------------------------------
     9. Map: load the embed only when asked (performance & privacy)
     ------------------------------------------------------------------ */
  document.querySelectorAll("[data-map-load]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var frame = btn.closest(".map-frame");
      var ifr = document.createElement("iframe");
      ifr.src = frame.getAttribute("data-map-src");
      ifr.title = "Карта: Villa LIVORNO, вулиця Стаїще 489, Поляниця";
      ifr.loading = "lazy";
      ifr.referrerPolicy = "no-referrer-when-downgrade";
      ifr.allowFullscreen = true;
      frame.appendChild(ifr);
      var ph = frame.querySelector(".map-placeholder"); if (ph) ph.remove();
    });
  });

  /* ------------------------------------------------------------------
     10. Exely online booking engine (booking page) with lead-form fallback
     ------------------------------------------------------------------ */
  var engine = document.getElementById("be-booking-form");
  if (engine && CONFIG.bookingEngine) {
    var wrap = engine.closest(".engine-wrap");
    // pass dates chosen on the site to the engine (TravelLine/Exely URL params)
    var q = new URLSearchParams(location.search);
    if (q.get("checkin") && !q.get("date")) {
      var nights = q.get("checkout") ? Math.max(1, Math.round((new Date(q.get("checkout")) - new Date(q.get("checkin"))) / 864e5)) : 1;
      q.set("date", q.get("checkin")); q.set("nights", nights);
      var ad = parseInt(q.get("guests"), 10); if (ad) q.set("adults", ad);
      history.replaceState(null, "", location.pathname + "?" + q.toString() + location.hash);
    }
    var poll, failed = false;
    function failEngine() {
      if (failed || wrap.classList.contains("is-ready")) return;
      failed = true; clearInterval(poll); wrap.classList.add("is-failed");
      var msg = wrap.querySelector("[data-engine-msg]");
      if (msg) msg.innerHTML = '<p>Онлайн-модуль бронювання зараз недоступний. Залиште заявку або зателефонуйте у відділ бронювання — ми підтвердимо наявність і ціну.</p>' +
        '<div class="engine-actions"><a class="btn" href="#booking-form">Залишити заявку</a><a class="btn btn--ghost" href="tel:+380974892020">+38 (097) 489-20-20</a></div>';
    }
    (function (n) {
      var qq = [["setContext", CONFIG.bookingEngine, "uk"], ["embed", "booking-form", { container: "be-booking-form" }]];
      var t = n.bookingengine = n.bookingengine || {}, o = t.integration = t.integration || {};
      o.__cq = o.__cq ? o.__cq.concat(qq) : qq;
      if (o.__loader) return; o.__loader = true;
      var head = document.head;
      function tryHosts(list) {
        if (!list.length) { failEngine(); return; }
        var sc = document.createElement("script"); sc.async = true; sc.src = "https://" + list[0] + "/integration/loader.js";
        sc.onerror = sc.onload = function () {
          if (!(n.bookingengine && n.bookingengine.integration && n.bookingengine.integration.loaded)) { head.removeChild(sc); tryHosts(list.slice(1)); }
        };
        head.appendChild(sc);
      }
      tryHosts(["ua-ibe.hopenapi.com", "ibe.hopenapi.com", "ibe.behopenapi.com"]);
    })(window);
    var t0 = Date.now();
    poll = setInterval(function () {
      var ready = engine.querySelector("iframe, form, [class*='tl-'], [class*='be-']");
      if (ready) { clearInterval(poll); wrap.classList.add("is-ready"); return; }
      if (Date.now() - t0 > 12000) failEngine();
    }, 400);
  }

  /* Google Tag Manager — only on the production domain, so previews don't skew analytics */
  if (CONFIG.gtm && CONFIG.productionHost && location.hostname.replace(/^www\./, "") === CONFIG.productionHost) {
    (function (w, d, s, l, i) { w[l] = w[l] || []; w[l].push({ "gtm.start": new Date().getTime(), event: "gtm.js" });
      var f = d.getElementsByTagName(s)[0], j = d.createElement(s); j.async = true; j.src = "https://www.googletagmanager.com/gtm.js?id=" + i; f.parentNode.insertBefore(j, f);
    })(window, document, "script", "dataLayer", CONFIG.gtm);
  }

  /* Year in footer */
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
