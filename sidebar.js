// ============================================
// SIDEBAR.JS — Lógica compartilhada da sidebar
// ============================================

// Toggle sidebar principal
const btn = document.getElementById('btnToggleSidebar');
const shell = document.querySelector('.site-shell');
if (btn && shell) {
  btn.addEventListener('click', () => {
    shell.classList.toggle('sidebar-hidden');
    if (shell.classList.contains('sidebar-hidden')) {
      btn.textContent = '≡';
      btn.setAttribute('aria-label', 'Mostrar barra lateral');
    } else {
      btn.textContent = '☰';
      btn.setAttribute('aria-label', 'Esconder barra lateral');
    }
  });
}

// Botão voltar
const btnVoltar = document.getElementById('btnVoltar');
if (btnVoltar) {
  btnVoltar.addEventListener('click', () => {
    window.location.href = '../index.html';
  });
}

// ============================================
// HANDLERS DAS CATEGORIAS (nível 1)
// ============================================
const titulos = document.querySelectorAll('.categoria-titulo');
titulos.forEach((titulo) => {
  const lista = titulo.nextElementSibling;
  if (!lista || !lista.classList.contains('lista-topicos')) return;
  if (titulo.id.startsWith('serie-')) return; // Pula handlers de série (nível 2)
  const itens = Array.from(lista.querySelectorAll('li'));
  function abrir() {
    lista.style.display = 'block';
    lista.style.visibility = 'visible';
    void lista.offsetHeight;
    itens.forEach((li, i) => {
      li.style.animation = 'none';
      li.offsetHeight;
      li.style.animation = 'slideFadeIn 0.3s ease forwards';
      li.style.animationDelay = `${i * 70}ms`;
    });
    titulo.setAttribute('aria-expanded', 'true');
  }
  function fechar() {
    const ultimo = itens.length - 1;
    itens.forEach((li, i) => {
      li.style.animation = 'none';
      li.offsetHeight;
      li.style.animation = 'slideFadeOut 0.2s ease forwards';
      li.style.animationDelay = `${i * 60}ms`;
    });
    setTimeout(() => {
      lista.style.display = 'none';
      lista.style.visibility = 'hidden';
      itens.forEach(li => { li.style.animation = 'none'; });
    }, ultimo * 60 + 250);
    titulo.setAttribute('aria-expanded', 'false');
  }
  titulo.addEventListener('click', () => {
    const aberto = lista.style.display === 'block';
    if (aberto) { fechar(); } else { abrir(); }
  });
  titulo.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' || e.key === ' ') {
      e.preventDefault();
      titulo.click();
    }
  });
});

// ============================================
// HANDLERS DAS SÉRIES (nível 2)
// ============================================
function createSerieHandler(btnId, listaId) {
  const btn = document.getElementById(btnId);
  const lista = document.getElementById(listaId);
  if (!btn || !lista) return;
  const itens = Array.from(lista.querySelectorAll('li'));
  function abrir() {
    lista.style.display = 'block';
    lista.style.visibility = 'visible';
    void lista.offsetHeight;
    itens.forEach((li, idx) => {
      li.style.animation = 'none';
      li.offsetHeight;
      li.style.animation = 'slideFadeIn 0.3s ease forwards';
      li.style.animationDelay = `${idx * 60}ms`;
    });
    btn.setAttribute('aria-expanded', 'true');
  }
  function fechar() {
    const ultimo = itens.length - 1;
    itens.forEach((li, idx) => {
      li.style.animation = 'none';
      li.offsetHeight;
      li.style.animation = 'slideFadeOut 0.2s ease forwards';
      li.style.animationDelay = `${idx * 50}ms`;
    });
    setTimeout(() => {
      lista.style.display = 'none';
      lista.style.visibility = 'hidden';
      itens.forEach(li => { li.style.animation = 'none'; });
    }, ultimo * 50 + 200);
    btn.setAttribute('aria-expanded', 'false');
  }
  btn.addEventListener('click', () => {
    const aberto = lista.style.display === 'block';
    if (aberto) { fechar(); } else { abrir(); }
  });
  btn.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' || e.key === ' ') {
      e.preventDefault();
      btn.click();
    }
  });
}

// Handlers existentes
createSerieHandler('serie-operacao-prato', 'capitulos-operacao-prato');
createSerieHandler('serie-varginha-1996', 'capitulos-varginha-1996');
createSerieHandler('serie-continentes-perdidos', 'capitulos-continentes-perdidos');
createSerieHandler('serie-mapinguari', 'capitulos-mapinguari');
createSerieHandler('serie-civilizacao-amazonica-pre-colombiana', 'capitulos-civilizacao-amazonica-pre-colombiana');
createSerieHandler('serie-arquivo-inga', 'capitulos-arquivo-inga');
createSerieHandler('serie-evento-tunguska-1908', 'capitulos-evento-tunguska-1908');
createSerieHandler('serie-luzes-hessdalen', 'capitulos-luzes-hessdalen');
createSerieHandler('serie-projeto-blue-book-eua', 'capitulos-projeto-blue-book-eua');
createSerieHandler('serie-o-algoritmo-da-memoria', 'capitulos-o-algoritmo-da-memoria');
createSerieHandler('serie-a-ultima-estacao', 'capitulos-a-ultima-estacao');
createSerieHandler('serie-o-homem-que-sonhava-numeros', 'capitulos-o-homem-que-sonhava-numeros');
createSerieHandler('serie-o-silencio-de-blackwood', 'capitulos-o-silencio-de-blackwood');

// NOVA SÉRIE: A Biblioteca dos Nomes Apagados
createSerieHandler('serie-a-biblioteca-dos-nomes-apagados', 'capitulos-a-biblioteca-dos-nomes-apagados');
// NOVA SÉRIE: A Última Frequência
createSerieHandler('serie-a-ultima-frequencia', 'capitulos-a-ultima-frequencia');
// NOVA SÉRIE: Valensole 1965
createSerieHandler('serie-valensole-1965', 'capitulos-valensole-1965');
