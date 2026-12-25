// site.js — comportamento único do site ZAMBRIA (sidebar + toggles).
// A sidebar é montada a partir de catalogo.js (window.ZAMBRIA_CATALOGO).
// Regras: abas sempre recolhidas ao abrir; IDs e variáveis só em ASCII.
(function () {
  "use strict";

  function escapar(texto) {
    return String(texto)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function montarSidebar(aside) {
    var catalogo = window.ZAMBRIA_CATALOGO || [];
    var prefixo = aside.getAttribute("data-prefixo") || "";
    var caminhoAtual = window.location.pathname;
    var partes = [];
    partes.push(
      '<div class="sidebar-header"><div class="site-title">ZAMBRIA</div>' +
        '<div class="site-subtitle">O Insólito Presente</div></div>'
    );
    catalogo.forEach(function (categoria) {
      partes.push("<!-- Categoria: " + escapar(categoria.titulo) + " -->");
      partes.push('<div class="categoria-grupo">');
      partes.push(
        '  <div class="categoria-titulo" id="categoria-' + categoria.slug +
          '" role="button" tabindex="0" aria-expanded="false">' +
          escapar(categoria.titulo) + "</div>"
      );
      partes.push(
        '  <ul class="lista-topicos" id="lista-' + categoria.slug +
          '" style="display: none">'
      );
      categoria.series.forEach(function (serie) {
        var rotulo = serie.status === "concluida" ? "concluída" : "em andamento";
        partes.push("    <li>");
        partes.push(
          '      <div class="categoria-titulo nivel-2" id="serie-' + serie.slug +
            '" role="button" tabindex="0" aria-expanded="false">' +
            escapar(serie.titulo) +
            ' <span class="serie-status serie-status-' + serie.status + '">' +
            rotulo + "</span></div>"
        );
        partes.push(
          '      <ul class="lista-topicos nivel-2" id="capitulos-' + serie.slug +
            '" style="display: none">'
        );
        serie.capitulos.forEach(function (arquivo, indice) {
          var ativo = caminhoAtual.endsWith("/posts/" + arquivo) ? ' class="ativo"' : "";
          partes.push(
            '        <li><a href="' + prefixo + "posts/" + arquivo + '"' + ativo +
              ">Capítulo " + (indice + 1) + "</a></li>"
          );
        });
        partes.push("      </ul>");
        partes.push("    </li>");
      });
      partes.push("  </ul>");
      partes.push("</div>");
    });
    aside.innerHTML = partes.join("\n");
  }

  function alternarLista(botao, lista) {
    var itens = Array.from(lista.querySelectorAll(":scope > li"));
    var aberto = lista.style.display === "block";
    if (aberto) {
      itens.forEach(function (li, idx) {
        li.style.animation = "none";
        void li.offsetHeight;
        li.style.animation = "slideFadeOut 0.2s ease forwards";
        li.style.animationDelay = `${idx * 50}ms`;
      });
      var ultimo = Math.max(itens.length - 1, 0);
      setTimeout(function () {
        lista.style.display = "none";
        lista.style.visibility = "hidden";
        itens.forEach(function (li) { li.style.animation = "none"; });
      }, ultimo * 50 + 200);
      botao.setAttribute("aria-expanded", "false");
    } else {
      lista.style.display = "block";
      lista.style.visibility = "visible";
      void lista.offsetHeight;
      itens.forEach(function (li, idx) {
        li.style.animation = "none";
        void li.offsetHeight;
        li.style.animation = "slideFadeIn 0.3s ease forwards";
        li.style.animationDelay = `${idx * 60}ms`;
      });
      botao.setAttribute("aria-expanded", "true");
    }
  }

  function ligarAbas(aside) {
    aside.querySelectorAll(".categoria-titulo").forEach(function (botao) {
      var lista = botao.nextElementSibling;
      if (!lista || lista.tagName !== "UL") return;
      botao.addEventListener("click", function () { alternarLista(botao, lista); });
      botao.addEventListener("keydown", function (evento) {
        if (evento.key === "Enter" || evento.key === " ") {
          evento.preventDefault();
          botao.click();
        }
      });
    });
  }

  function ligarToggleSidebar() {
    var btn = document.getElementById("btnToggleSidebar");
    var shell = document.querySelector(".site-shell");
    if (!btn || !shell) return;
    btn.addEventListener("click", function () {
      shell.classList.toggle("sidebar-hidden");
      if (shell.classList.contains("sidebar-hidden")) {
        btn.textContent = "≡";
        btn.setAttribute("aria-label", "Mostrar barra lateral");
      } else {
        btn.textContent = "☰";
        btn.setAttribute("aria-label", "Esconder barra lateral");
      }
    });
  }

  function ligarBotaoVoltar() {
    var btnVoltar = document.getElementById("btnVoltar");
    if (!btnVoltar) return;
    btnVoltar.addEventListener("click", function () {
      window.location.href = "../index.html";
    });
  }

  var aside = document.getElementById("sidebar-zambria");
  if (aside) {
    montarSidebar(aside);
    ligarAbas(aside);
  }
  ligarToggleSidebar();
  ligarBotaoVoltar();
})();
