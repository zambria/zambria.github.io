// site.js — comportamento do ZAMBRIA (O Insólito Presente)
// Redesign 2026-12-25: sem sidebar. Navegação é o "arquivo" sob demanda:
// overlay recolhido ao abrir (regra do Erico), com busca no catálogo.
// IDs e variáveis só em ASCII.
(function () {
  "use strict";

  var prefixo = document.body.getAttribute("data-prefixo") || "";
  var catalogo = window.ZAMBRIA_CATALOGO || [];
  var buscaDados = window.ZAMBRIA_BUSCA || [];

  function esc(texto) {
    return String(texto)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }
  function dois(n) { return (n < 10 ? "0" : "") + n; }
  function normalizar(texto) {
    return String(texto).toLowerCase()
      .normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  }

  // ---------- Overlay do arquivo ----------
  var overlay = document.createElement("div");
  overlay.id = "arquivo-overlay";
  overlay.setAttribute("role", "dialog");
  overlay.setAttribute("aria-modal", "true");
  overlay.setAttribute("aria-label", "Arquivo de séries e capítulos");
  overlay.setAttribute("aria-hidden", "true");

  var htmlCategorias = catalogo.map(function (categoria, i) {
    var totalCaps = categoria.series.reduce(function (soma, serie) {
      return soma + serie.capitulos.length;
    }, 0);
    var series = categoria.series.map(function (serie) {
      var rotulo = serie.status === "concluida" ? "concluída" : "em andamento";
      return '<li><a href="' + prefixo + "series/" + serie.slug + '.html">' +
        "<span>" + esc(serie.titulo) + "</span>" +
        '<span class="arquivo-contagem">' + rotulo + " · " +
        serie.capitulos.length + (serie.capitulos.length === 1 ? " capítulo" : " capítulos") +
        "</span></a></li>";
    }).join("");
    return '<div class="arquivo-categoria">' +
      '<button type="button" class="arquivo-categoria-btn" aria-expanded="false">' +
      '<span class="arquivo-num">' + dois(i + 1) + "</span>" +
      '<span class="arquivo-categoria-nome">' + esc(categoria.titulo) + "</span>" +
      '<span class="arquivo-contagem">' + categoria.series.length +
      (categoria.series.length === 1 ? " série" : " séries") + " · " + totalCaps +
      (totalCaps === 1 ? " capítulo" : " capítulos") + "</span>" +
      '<span class="arquivo-seta" aria-hidden="true">+</span>' +
      "</button>" +
      '<ul class="arquivo-series">' + series + "</ul>" +
      "</div>";
  }).join("");

  overlay.innerHTML =
    '<div class="arquivo-inner">' +
    '<div class="arquivo-cabecalho">' +
    "<h2>O <span>Arquivo</span></h2>" +
    '<button type="button" class="btn-fechar-arquivo" id="btn-fechar-arquivo">Fechar ✕</button>' +
    "</div>" +
    '<div class="busca-arquivo">' +
    '<label for="busca-arquivo">Buscar no arquivo</label>' +
    '<input type="search" id="busca-arquivo" placeholder="Série, caso, capítulo…" autocomplete="off">' +
    "</div>" +
    '<ul class="busca-resultados" id="busca-resultados" hidden></ul>' +
    '<div id="arquivo-lista">' + htmlCategorias + "</div>" +
    "</div>";
  document.body.appendChild(overlay);

  var campoBusca = overlay.querySelector("#busca-arquivo");
  var resultados = overlay.querySelector("#busca-resultados");
  var listaCategorias = overlay.querySelector("#arquivo-lista");
  var ultimoFoco = null;

  function abrirArquivo(focarBusca) {
    ultimoFoco = document.activeElement;
    overlay.classList.add("aberto");
    overlay.setAttribute("aria-hidden", "false");
    document.body.style.overflow = "hidden";
    if (focarBusca) {
      setTimeout(function () { campoBusca.focus(); }, 60);
    } else {
      overlay.querySelector("#btn-fechar-arquivo").focus();
    }
  }
  function fecharArquivo() {
    overlay.classList.remove("aberto");
    overlay.setAttribute("aria-hidden", "true");
    document.body.style.overflow = "";
    if (ultimoFoco && ultimoFoco.focus) ultimoFoco.focus();
  }

  document.querySelectorAll("[data-abrir-arquivo]").forEach(function (botao) {
    botao.addEventListener("click", function () {
      abrirArquivo(botao.getAttribute("data-abrir-arquivo") === "busca");
    });
  });
  overlay.querySelector("#btn-fechar-arquivo").addEventListener("click", fecharArquivo);
  document.addEventListener("keydown", function (evento) {
    if (evento.key === "Escape" && overlay.classList.contains("aberto")) fecharArquivo();
  });
  overlay.addEventListener("click", function (evento) {
    if (evento.target === overlay) fecharArquivo();
  });

  // Categorias nascem recolhidas; abrir é gesto do leitor
  overlay.querySelectorAll(".arquivo-categoria-btn").forEach(function (botao) {
    botao.addEventListener("click", function () {
      var grupo = botao.parentElement;
      var aberta = grupo.classList.toggle("aberta");
      botao.setAttribute("aria-expanded", aberta ? "true" : "false");
    });
  });

  // ---------- Busca ----------
  campoBusca.addEventListener("input", function () {
    var termo = normalizar(campoBusca.value.trim());
    if (termo.length < 2) {
      resultados.hidden = true;
      resultados.innerHTML = "";
      listaCategorias.hidden = false;
      return;
    }
    var achados = buscaDados.filter(function (item) {
      return normalizar(item.titulo + " " + item.detalhe).indexOf(termo) !== -1;
    }).slice(0, 30);
    listaCategorias.hidden = true;
    resultados.hidden = false;
    if (!achados.length) {
      resultados.innerHTML = '<li class="busca-vazia">Nada no arquivo com esse nome. O silêncio também é um registro.</li>';
      return;
    }
    resultados.innerHTML = achados.map(function (item) {
      return '<li><a href="' + prefixo + esc(item.url) + '">' +
        '<span class="busca-titulo">' + esc(item.titulo) + "</span>" +
        '<span class="busca-detalhe">' + esc(item.detalhe) + "</span></a></li>";
    }).join("");
  });

  // ---------- Progresso de leitura (só onde o elemento existe) ----------
  var barra = document.getElementById("progresso-leitura");
  if (barra) {
    var atualizarProgresso = function () {
      var altura = document.documentElement.scrollHeight - window.innerHeight;
      var fracao = altura > 0 ? window.scrollY / altura : 0;
      barra.style.width = Math.min(100, Math.max(0, fracao * 100)) + "%";
    };
    window.addEventListener("scroll", atualizarProgresso, { passive: true });
    atualizarProgresso();
  }

  // ---------- Revelação suave ao rolar ----------
  var alvos = document.querySelectorAll(".revelar");
  if ("IntersectionObserver" in window && alvos.length) {
    var observador = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (entrada) {
        if (entrada.isIntersecting) {
          entrada.target.classList.add("visivel");
          observador.unobserve(entrada.target);
        }
      });
    }, { threshold: 0.08 });
    alvos.forEach(function (alvo) { observador.observe(alvo); });
  } else {
    alvos.forEach(function (alvo) { alvo.classList.add("visivel"); });
  }

  // ---------- Atmosfera: névoa, relâmpago e som ----------
  // Pedido do Erico (2026-12-25): toque sutil sobre a foto dele.
  // Névoa deriva devagar (CSS), relâmpago é clarão raro e fraco,
  // som de fogueira e vento só liga no botão SOM (sem autoplay).
  var reduzMovimento = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var ehLeitura = /\/posts\//.test(window.location.pathname);
  if (ehLeitura) document.body.classList.add("pagina-leitura");

  var nevoa = document.createElement("div");
  nevoa.className = "nevoa";
  nevoa.setAttribute("aria-hidden", "true");
  nevoa.innerHTML = '<div class="nevoa-camada nevoa-camada-1"></div>' +
    '<div class="nevoa-camada nevoa-camada-2"></div>';
  document.body.insertBefore(nevoa, document.body.firstChild);

  var relampago = document.createElement("div");
  relampago.className = "relampago";
  relampago.setAttribute("aria-hidden", "true");
  document.body.insertBefore(relampago, document.body.firstChild);

  // Relâmpago: intervalos longos e irregulares, clarão fraco com
  // dois pulsos suaves (atmosfera, não susto; nada de strobo).
  var relampagoTimer = null;
  function dispararRelampago() {
    var pico = ehLeitura ? 0.34 : 0.55;
    relampago.style.setProperty("--relampago-x",
      (18 + Math.random() * 64).toFixed(1) + "%");
    if (relampago.animate) {
      relampago.animate([
        { opacity: 0 },
        { opacity: pico, offset: 0.14 },
        { opacity: pico * 0.32, offset: 0.34 },
        { opacity: pico * 0.68, offset: 0.5 },
        { opacity: 0 }
      ], { duration: 680, easing: "ease-out" });
    }
  }
  function agendarRelampago(primeiro) {
    if (reduzMovimento) return;
    var min = primeiro ? 7000 : (ehLeitura ? 17000 : 11000);
    var max = primeiro ? 15000 : (ehLeitura ? 42000 : 30000);
    relampagoTimer = setTimeout(function () {
      if (!document.hidden) dispararRelampago();
      agendarRelampago(false);
    }, min + Math.random() * (max - min));
  }
  agendarRelampago(true);
  // Gancho discreto para conferência manual no console
  window.ZAMBRIA_RELAMPAGO = dispararRelampago;

  // ---------- Som: fogueira e vento sintetizados (WebAudio) ----------
  // Zero arquivo, zero licença. Vento = ruído filtrado com rajadas
  // lentas; fogueira = base grave + estalos aleatórios. Volume
  // final bem baixinho, com fade-in/out. Desligado por padrão.
  var audio = null; // { ctx, master, estaloTimer, ligado }
  function criarAudio() {
    var Ctx = window.AudioContext || window.webkitAudioContext;
    if (!Ctx) return null;
    var ctx = new Ctx();
    var master = ctx.createGain();
    master.gain.value = 0;
    master.connect(ctx.destination);

    // Buffer de ruído reutilizado por vento e fogueira
    var dur = 3;
    var buffer = ctx.createBuffer(1, ctx.sampleRate * dur, ctx.sampleRate);
    var dados = buffer.getChannelData(0);
    var ultimo = 0;
    for (var i = 0; i < dados.length; i++) {
      // Ruído levemente rosado: mais macio que o branco puro
      var branco = Math.random() * 2 - 1;
      ultimo = (ultimo + 0.02 * branco) / 1.02;
      dados[i] = ultimo * 3.2;
    }
    // Vento: passa-baixa com rajadas (LFO no ganho e no filtro).
    // As fontes de ruído nascem em iniciarFontes (uso único).
    var filtroVento = ctx.createBiquadFilter();
    filtroVento.type = "lowpass";
    filtroVento.frequency.value = 320;
    filtroVento.Q.value = 0.4;
    var ganhoVento = ctx.createGain();
    ganhoVento.gain.value = 0.055;
    filtroVento.connect(ganhoVento);
    ganhoVento.connect(master);
    var lfoGanho = ctx.createOscillator();
    lfoGanho.frequency.value = 0.07;
    var lfoGanhoAmp = ctx.createGain();
    lfoGanhoAmp.gain.value = 0.026;
    lfoGanho.connect(lfoGanhoAmp);
    lfoGanhoAmp.connect(ganhoVento.gain);
    var lfoFiltro = ctx.createOscillator();
    lfoFiltro.frequency.value = 0.045;
    var lfoFiltroAmp = ctx.createGain();
    lfoFiltroAmp.gain.value = 110;
    lfoFiltro.connect(lfoFiltroAmp);
    lfoFiltroAmp.connect(filtroVento.frequency);

    // Fogueira: base grave contínua, bem por baixo do vento
    var filtroFogo = ctx.createBiquadFilter();
    filtroFogo.type = "lowpass";
    filtroFogo.frequency.value = 170;
    var ganhoFogo = ctx.createGain();
    ganhoFogo.gain.value = 0.05;
    filtroFogo.connect(ganhoFogo);
    ganhoFogo.connect(master);

    return {
      ctx: ctx, master: master, buffer: buffer,
      lfos: [lfoGanho, lfoFiltro],
      filtroVento: filtroVento, filtroFogo: filtroFogo,
      estaloTimer: null, ligado: false, iniciado: false
    };
  }
  function iniciarFontes(a) {
    if (a.iniciado) return;
    a.iniciado = true;
    // Recria as fontes ligadas aos filtros (BufferSource é de uso único)
    [a.filtroVento, a.filtroFogo].forEach(function (filtro) {
      var fonte = a.ctx.createBufferSource();
      fonte.buffer = a.buffer;
      fonte.loop = true;
      fonte.connect(filtro);
      fonte.start();
    });
    a.lfos.forEach(function (lfo) { lfo.start(); });
  }
  function estalo(a) {
    if (!a.ligado || document.hidden) return;
    var ctx = a.ctx;
    var dur = 0.025 + Math.random() * 0.06;
    var buf = ctx.createBuffer(1, Math.ceil(ctx.sampleRate * dur), ctx.sampleRate);
    var d = buf.getChannelData(0);
    for (var i = 0; i < d.length; i++) {
      d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / d.length, 2.4);
    }
    var fonte = ctx.createBufferSource();
    fonte.buffer = buf;
    var filtro = ctx.createBiquadFilter();
    filtro.type = "bandpass";
    filtro.frequency.value = 850 + Math.random() * 1900;
    filtro.Q.value = 0.9;
    var ganho = ctx.createGain();
    ganho.gain.value = 0.03 + Math.random() * 0.10;
    fonte.connect(filtro);
    filtro.connect(ganho);
    ganho.connect(a.master);
    fonte.start();
    // De vez em quando, rajada curta de estalos
    if (Math.random() < 0.22) {
      setTimeout(function () { if (a.ligado) estalo(a); }, 40 + Math.random() * 120);
      return;
    }
    a.estaloTimer = setTimeout(function () { estalo(a); },
      70 + Math.random() * 750);
  }
  function ligarSom(a) {
    iniciarFontes(a);
    a.ligado = true;
    a.ctx.resume();
    var t = a.ctx.currentTime;
    a.master.gain.cancelScheduledValues(t);
    a.master.gain.setValueAtTime(a.master.gain.value, t);
    a.master.gain.linearRampToValueAtTime(0.85, t + 2.4);
    clearTimeout(a.estaloTimer);
    a.estaloTimer = setTimeout(function () { estalo(a); }, 350);
  }
  function desligarSom(a) {
    a.ligado = false;
    clearTimeout(a.estaloTimer);
    var t = a.ctx.currentTime;
    a.master.gain.cancelScheduledValues(t);
    a.master.gain.setValueAtTime(a.master.gain.value, t);
    a.master.gain.linearRampToValueAtTime(0, t + 0.9);
    setTimeout(function () { if (!a.ligado) a.ctx.suspend(); }, 1000);
  }

  var nav = document.querySelector(".topo-nav");
  if (nav && (window.AudioContext || window.webkitAudioContext)) {
    var btnSom = document.createElement("button");
    btnSom.type = "button";
    btnSom.className = "btn-som";
    btnSom.id = "btn-som";
    btnSom.setAttribute("aria-pressed", "false");
    btnSom.setAttribute("aria-label", "Ligar som ambiente de fogueira e vento");
    btnSom.innerHTML = '<span class="som-ponto" aria-hidden="true"></span>Som';
    nav.insertBefore(btnSom, nav.firstChild);
    btnSom.addEventListener("click", function () {
      if (!audio) audio = criarAudio();
      if (!audio) return;
      if (audio.ligado) {
        desligarSom(audio);
        btnSom.setAttribute("aria-pressed", "false");
        btnSom.setAttribute("aria-label", "Ligar som ambiente de fogueira e vento");
      } else {
        ligarSom(audio);
        btnSom.setAttribute("aria-pressed", "true");
        btnSom.setAttribute("aria-label", "Desligar som ambiente de fogueira e vento");
      }
    });
  }

  // Aba oculta: névoa pausa, relâmpago não dispara, som suspende.
  // Ao voltar, retoma só o que estava ligado.
  document.addEventListener("visibilitychange", function () {
    document.body.classList.toggle("atmosfera-pausada", document.hidden);
    if (audio && audio.ligado) {
      if (document.hidden) {
        audio.ctx.suspend();
      } else {
        audio.ctx.resume();
        clearTimeout(audio.estaloTimer);
        audio.estaloTimer = setTimeout(function () { estalo(audio); }, 400);
      }
    }
  });
})();
