/* MizuLab — interações. Os dados editáveis ficam em config.js */
(function () {
  "use strict";

  var cfg = window.MIZULAB || {};
  var projetos = cfg.projetos || [];
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  /* ---------- WhatsApp ---------- */
  function waLink(texto) {
    var wa = cfg.whatsapp || {};
    var numero = String(wa.numero || "").replace(/\D/g, "");
    var msg = encodeURIComponent(texto || wa.mensagem || "");
    return "https://wa.me/" + numero + (msg ? "?text=" + msg : "");
  }
  if (!cfg.whatsapp || !String(cfg.whatsapp.numero || "").replace(/\D/g, "")) {
    console.warn("[MizuLab] Número de WhatsApp não configurado. Edite 'whatsapp.numero' em config.js.");
  }
  document.querySelectorAll("[data-wa]").forEach(function (a) {
    a.href = waLink();
    a.target = "_blank";
    a.rel = "noopener";
  });

  /* ---------- E-mail e redes ---------- */
  if (cfg.email) {
    var emailBox = document.getElementById("contact-email");
    var emailLink = emailBox.querySelector("a");
    emailLink.href = "mailto:" + cfg.email;
    emailLink.textContent = cfg.email;
    emailBox.hidden = false;
  }
  var nomesRedes = { instagram: "Instagram", linkedin: "LinkedIn", behance: "Behance", tiktok: "TikTok", youtube: "YouTube" };
  var redes = cfg.redes || {};
  var socials = document.getElementById("socials");
  var socialHtml = Object.keys(redes).filter(function (k) { return redes[k]; }).map(function (k) {
    return '<li><a href="' + esc(redes[k]) + '" target="_blank" rel="noopener">' + esc(nomesRedes[k] || k) + ' <span aria-hidden="true">↗</span></a></li>';
  }).join("");
  if (socialHtml) { socials.innerHTML = socialHtml; socials.hidden = false; }

  /* ---------- Prévias de site ---------- */
  function mock(p) {
    var c = p.cores || {};
    var style = "--m-bg:" + c.bg + ";--m-fg:" + c.fg + ";--m-ac:" + c.ac + ";--m-soft:" + c.soft;
    var layout = p.layout || "split";
    var art = '<div class="m-art m-art--' + esc(p.arte || "sun") + '"></div>';
    var lines = '<div class="m-lines"><u></u><u></u><u></u></div>';
    var btns = '<div class="m-btns"><span class="m-btn">' + esc(p.botao) + '</span><span class="m-btn m-btn--ghost"></span></div>';
    var h = '<p class="m-h">' + esc(p.titulo_site) + "</p>";
    var eb = '<p class="m-eyebrow">' + esc(p.chamada) + "</p>";
    var body;

    if (layout === "centered") {
      body = '<div class="m-center">' + eb + h + btns + "</div>" + art;
    } else if (layout === "shop") {
      var prods = "";
      ["R$ 189", "R$ 149", "R$ 229", "R$ 99"].forEach(function (pr) {
        prods += '<div class="m-prod">' + art + "<u></u><b>" + pr + "</b></div>";
      });
      body = '<div class="m-shophead"><div>' + eb + h + "</div>" + '<span class="m-btn">' + esc(p.botao) + "</span></div>" +
             '<div class="m-grid">' + prods + "</div>";
    } else if (layout === "editorial") {
      body = eb + h + art +
        '<div class="m-cols">' +
          ["01", "02", "03"].map(function (n) { return "<div><span>" + n + "</span>" + '<div class="m-lines"><u></u><u></u></div></div>'; }).join("") +
        "</div>";
    } else {
      body = '<div class="m-hero"><div class="m-copy">' + eb + h + lines + btns + "</div>" + art + "</div>" +
             '<div class="m-row"><div></div><div></div><div></div></div>';
    }

    return '<div class="mock mock--' + esc(layout) + " mock--" + (p.fonte === "serif" ? "serif" : "sans") + '" style="' + esc(style) + '">' +
      '<div class="mock__bar"><i></i><i></i><i></i><span class="mock__url">' + esc(p.url) + "</span></div>" +
      '<div class="mock__page"><div class="m-nav"><b>' + esc(p.marca) + '</b><span class="m-links"><u></u><u></u><u></u></span><span class="m-cta"></span></div>' +
      body + "</div></div>";
  }

  /* Hero: três primeiras prévias */
  var stack = document.getElementById("hero-stack");
  if (stack) stack.innerHTML = projetos.slice(0, 3).map(mock).join("");

  /* Grade de projetos com filtro */
  var grid = document.getElementById("projects");
  function renderProjects(filtro) {
    var lista = projetos.filter(function (p) { return filtro === "todos" || p.filtro === filtro; });
    grid.innerHTML = lista.map(function (p, i) {
      var c = p.cores || {};
      var visual = p.imagem
        ? '<img class="project__img" src="' + esc(p.imagem) + '" alt="Prévia do conceito ' + esc(p.titulo) + '" loading="lazy">'
        : mock(p);
      return '<article class="project" style="animation-delay:' + (reduceMotion ? 0 : Math.min(i, 5) * 40) + 'ms">' +
        '<div class="project__frame" style="--glow:' + esc(c.ac) + '">' +
          '<span class="project__tag">Conceito demonstrativo</span>' + visual +
        "</div>" +
        '<div class="project__meta">' +
          '<span class="project__cat">' + esc(p.categoria) + "</span>" +
          '<span class="project__type">' + esc(p.tipo) + "</span>" +
          '<h3 class="project__title">' + esc(p.titulo) + "</h3>" +
          '<p class="project__desc">' + esc(p.descricao) + "</p>" +
          '<div class="project__palette" aria-hidden="true">' +
            [c.bg, c.soft, c.ac, c.fg].map(function (col) { return '<i style="background:' + esc(col) + '"></i>'; }).join("") +
          "</div>" +
        "</div></article>";
    }).join("");
  }
  if (grid) renderProjects("todos");

  document.querySelectorAll("[data-filter]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      document.querySelectorAll("[data-filter]").forEach(function (b) {
        b.classList.toggle("is-active", b === btn);
        b.setAttribute("aria-pressed", b === btn ? "true" : "false");
      });
      renderProjects(btn.getAttribute("data-filter"));
    });
  });

  /* ---------- Cabeçalho, menu e botão flutuante ---------- */
  var header = document.querySelector(".header");
  var fab = document.querySelector(".fab");
  var contato = document.getElementById("contato");
  function onScroll() {
    var y = window.scrollY;
    header.classList.toggle("is-scrolled", y > 20);
    var contactTop = contato.getBoundingClientRect().top;
    fab.classList.toggle("is-visible", y > window.innerHeight * 0.6 && contactTop > window.innerHeight * 0.5);
    updateProcess();
  }

  var burger = document.querySelector(".burger");
  var nav = document.getElementById("nav");
  function setMenu(open) {
    burger.setAttribute("aria-expanded", open ? "true" : "false");
    burger.setAttribute("aria-label", open ? "Fechar menu" : "Abrir menu");
    nav.classList.toggle("is-open", open);
    document.body.classList.toggle("menu-open", open);
  }
  burger.addEventListener("click", function () { setMenu(burger.getAttribute("aria-expanded") !== "true"); });
  nav.querySelectorAll("a").forEach(function (a) { a.addEventListener("click", function () { setMenu(false); }); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") setMenu(false); });

  /* Link ativo no menu */
  var navLinks = {};
  nav.querySelectorAll('a[href^="#"]').forEach(function (a) { navLinks[a.getAttribute("href").slice(1)] = a; });

  /* ---------- Processo: barra e etapa ativa ---------- */
  var steps = Array.prototype.slice.call(document.querySelectorAll(".step"));
  var bar = document.getElementById("process-bar");
  var stepsBox = document.querySelector(".steps");
  function updateProcess() {
    if (!stepsBox) return;
    var r = stepsBox.getBoundingClientRect();
    var mid = window.innerHeight * 0.55;
    var pct = Math.min(1, Math.max(0, (mid - r.top) / r.height));
    if (bar) bar.style.transform = "scaleX(" + pct.toFixed(3) + ")";
    steps.forEach(function (s) {
      var sr = s.getBoundingClientRect();
      s.classList.toggle("is-active", sr.top < mid);
    });
  }

  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  onScroll();

  /* ---------- Revelação ao rolar ---------- */
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("is-in"); io.unobserve(en.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    document.querySelectorAll(".reveal").forEach(function (el, i) {
      el.style.transitionDelay = reduceMotion ? "0ms" : (i % 3) * 60 + "ms";
      io.observe(el);
    });

    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        Object.keys(navLinks).forEach(function (id) {
          navLinks[id].classList.toggle("is-current", id === en.target.id);
        });
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    Object.keys(navLinks).forEach(function (id) { var s = document.getElementById(id); if (s) spy.observe(s); });
  } else {
    document.querySelectorAll(".reveal").forEach(function (el) { el.classList.add("is-in"); });
  }

  /* ---------- Formulário → WhatsApp ---------- */
  var form = document.getElementById("brief");
  var err = document.getElementById("brief-error");
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var d = new FormData(form);
    var nome = String(d.get("nome") || "").trim();
    var negocio = String(d.get("negocio") || "").trim();
    if (!nome || !negocio) {
      err.textContent = "Preencha seu nome e o tipo do seu negócio para continuar.";
      (nome ? form.negocio : form.nome).focus();
      return;
    }
    err.textContent = "";
    var extra = String(d.get("extra") || "").trim();
    var texto = "Olá, MizuLab! Meu nome é " + nome + ".\n" +
      "Tenho um negócio de: " + negocio + ".\n" +
      "Tenho interesse em: " + d.get("tipo") + "." +
      (extra ? "\n" + extra : "");
    window.open(waLink(texto), "_blank", "noopener");
  });

  var year = document.getElementById("year");
  if (year) year.textContent = new Date().getFullYear();
})();
