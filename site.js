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

  // ---------- Atmosfera: névoa, relâmpago distante e som com escolha ----------
  // Ideia do Erico (2026-12-25): a pessoa escolhe ouvir chuva com trovões
  // ou fogueira. Desligado por padrão; nada toca sem toque.
  var ehCapitulo = !!document.getElementById("progresso-leitura");
  var semMovimento = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  var atmosfera = document.createElement("div");
  atmosfera.className = "atmosfera" + (ehCapitulo ? " atmosfera-discreta" : "");
  atmosfera.setAttribute("aria-hidden", "true");
  atmosfera.innerHTML =
    '<div class="relampago-brilho"></div>' +
    '<div class="nuvens"></div>' +
    '<div class="nevoa nevoa-tras"></div>' +
    '<div class="nevoa nevoa-frente"></div>';
  document.body.appendChild(atmosfera);

  // Relâmpago atrás das nuvens: brilho fraco e difuso vazando pelas
  // bordas, subida e morte suaves, intervalos longos e irregulares.
  var brilho = atmosfera.querySelector(".relampago-brilho");
  var brilhoMax = ehCapitulo ? 0.1 : 0.2;
  function pulsoRelampago(forca) {
    brilho.style.transition = "opacity 0.9s ease-in";
    brilho.style.opacity = String(brilhoMax * forca);
    setTimeout(function () {
      brilho.style.transition = "opacity 2.4s ease-out";
      brilho.style.opacity = "0";
    }, 950);
  }
  function agendarRelampago() {
    var espera = ehCapitulo
      ? 30000 + Math.random() * 40000
      : 20000 + Math.random() * 30000;
    setTimeout(function () {
      if (!document.hidden) {
        brilho.style.setProperty("--relampago-x", (26 + Math.random() * 48) + "%");
        pulsoRelampago(0.75 + Math.random() * 0.25);
        if (Math.random() < 0.4) {
          setTimeout(function () { pulsoRelampago(0.45); }, 1600 + Math.random() * 1400);
        }
      }
      agendarRelampago();
    }, espera);
  }
  if (!semMovimento) agendarRelampago();

  // Som ambiente: chuva / fogueira / desligado, com fade e troca suave.
  var controleSom = document.createElement("div");
  controleSom.className = "som-controle";
  controleSom.setAttribute("role", "group");
  controleSom.setAttribute("aria-label", "Som ambiente");
  controleSom.innerHTML =
    '<span class="som-rotulo">Som</span>' +
    '<button type="button" data-som="chuva" aria-pressed="false">Chuva</button>' +
    '<span class="som-separador" aria-hidden="true">·</span>' +
    '<button type="button" data-som="fogueira" aria-pressed="false">Fogueira</button>';
  document.body.appendChild(controleSom);

  // Os mp3 viajam embutidos em base64 dentro de .js (a ferramenta de
  // push daqui não sobe binário) e só são baixados no primeiro toque.
  var faixas = {
    chuva: { script: "assets/audio/chuva-trovoes.js", variavel: "ZAMBRIA_AUDIO_CHUVA", volume: 0.55, audio: null, carregando: false },
    fogueira: { script: "assets/audio/fogueira.js", variavel: "ZAMBRIA_AUDIO_FOGUEIRA", volume: 0.72, audio: null, carregando: false }
  };
  var somAtual = null;
  var fadeTimer = null;

  function garantirAudio(nome, aoPronto) {
    var faixa = faixas[nome];
    if (faixa.audio) { aoPronto(faixa); return; }
    if (faixa.carregando) return;
    faixa.carregando = true;
    var tag = document.createElement("script");
    tag.src = prefixo + faixa.script;
    tag.onload = function () {
      faixa.carregando = false;
      faixa.audio = new Audio(window[faixa.variavel]);
      faixa.audio.loop = true;
      faixa.audio.volume = 0;
      aoPronto(faixa);
    };
    tag.onerror = function () { faixa.carregando = false; };
    document.head.appendChild(tag);
  }
  function marcarBotoes() {
    controleSom.querySelectorAll("button[data-som]").forEach(function (botao) {
      botao.setAttribute("aria-pressed",
        botao.getAttribute("data-som") === somAtual ? "true" : "false");
    });
  }
  // Fade cruzado: quem sai desce, quem entra sobe, sem corte seco.
  function transicaoSom(destino) {
    if (fadeTimer) clearInterval(fadeTimer);
    var saindo = somAtual && somAtual !== destino && faixas[somAtual].audio
      ? faixas[somAtual] : null;
    somAtual = destino;
    marcarBotoes();
    if (destino && !faixas[destino].audio) {
      // Primeiro toque nessa faixa: baixa o som e entra quando chegar,
      // se o leitor ainda quiser ele.
      garantirAudio(destino, function () {
        if (somAtual === destino) transicaoSom(destino);
      });
      destino = null;
    }
    var entrando = destino ? faixas[destino] : null;
    if (entrando) {
      var promessa = entrando.audio.play();
      if (promessa && promessa.catch) promessa.catch(function () {});
    }
    var passos = 36;
    var passo = 0;
    var volSaida = saindo ? saindo.audio.volume : 0;
    var volEntrada = entrando ? entrando.audio.volume : 0;
    fadeTimer = setInterval(function () {
      passo++;
      var t = passo / passos;
      if (saindo) saindo.audio.volume = Math.max(0, volSaida * (1 - t));
      if (entrando) entrando.audio.volume = Math.min(entrando.volume,
        volEntrada + (entrando.volume - volEntrada) * t);
      if (passo >= passos) {
        clearInterval(fadeTimer);
        fadeTimer = null;
        if (saindo) saindo.audio.pause();
      }
    }, 50);
  }
  controleSom.querySelectorAll("button[data-som]").forEach(function (botao) {
    botao.addEventListener("click", function () {
      var nome = botao.getAttribute("data-som");
      transicaoSom(somAtual === nome ? null : nome);
    });
  });
  // Aba escondida: o som pausa e não volta sozinho — controle é do leitor.
  document.addEventListener("visibilitychange", function () {
    if (document.hidden && somAtual) transicaoSom(null);
  });
})();
