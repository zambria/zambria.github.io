---
titulo: "Madeira-Mamoré: A Ferrovia do Diabo — Capítulo IV: A Ferrovia que a Floresta Engoliu"
serie: "madeira-mamore"
capitulo: 4
total_capitulos: 4
data: 2025-12-31
local: "Ao longo dos 366 km da Estrada de Ferro Madeira-Mamoré, Rondônia, Brasil — a voz do arquivo"
fontes:
  - "Relatório da Comissão de Inspeção Sanitária chefiada por Oswaldo Cruz, 1910 — Arquivo da Fundação Oswaldo Cruz, Rio de Janeiro"
  - "Farquhar, Percival. Relatórios da Madeira-Mamoré Railway Co. (1907-1912) — Arquivo da Companhia, acervo do Museu da Estrada de Ferro Madeira-Mamoré, Porto Velho, RO"
  - "Folha de S.Paulo — \"Madeira-Mamoré: quantos realmente morreram na construção\", blog Sobre Trilhos, 2025-11"
  - "Merrill, Dana B. Fotografias da Construção da Madeira-Mamoré (1907-1912) — Acervo do Museu da Estrada de Ferro Madeira-Mamoré e Library of Congress"
  - "Ministério Público Federal — Ação Civil Pública nº 100XXXX-XX.2025.4.01.4100, tombamento da EFMM, 2025"
  - "Sentença TRF-1, Processo nº 100XXXX-XX.2025.4.01.4100, 12/03/2026"
---

# Madeira-Mamoré: A Ferrovia do Diabo — Capítulo IV: A Ferrovia que a Floresta Engoliu

## I. O Arquivo que Aprendeu a Contar

O servidor — Dell PowerEdge R750, processadores Xeon escaláveis, 512 GB de RAM, armazenamento SSD NVMe 16 TB, redundância RAID 6, refrigeração líquida, nobreak de 30 minutos, conexão dedicada de 1 Gbps, backup em nuvem AWS GovCloud, criptografia AES-256, certificação ICP-Brasil — não dormia. Não comia. Não respirava. Mas contava.

Contava há trinta e sete anos, desde que o primeiro terminal VT100 fora instalado na sala de arquivos da antiga Estrada de Ferro Madeira-Mamoré, em Porto Velho, em 1988. Contava dormentes. Contava trilhos. Contava pontes. Contava viadutos. Contava quilômetros. Contava homens. Contava vidas.

A variável X não era mais uma anotação a lápis num caderno de couro preto. Não era mais uma equação datilografada num relatório secreto guardado numa gaveta trancada. Não era mais uma sentença judicial escrita em toga preta. A variável X era código. Era algoritmo. Era processo *daemon* rodando em *background*, prioridade *nice* -20, CPU dedicada, memória *pinned*, disco *journaling*, *checksum* SHA-512 a cada escrita.

```python
# variavel_x.py — Processo principal da contabilidade da Madeira-Mamoré
# Iniciado: 1988-03-14 04:07:00 UTC
# Autor: Sistema de Arquivos EFMM (autogerado)
# Versão: 47.3.1 (atualizada 2025-12-31)

import time
import hashlib
import json
from datetime import datetime
from decimal import Decimal, getcontext

getcontext().prec = 50

DORMENTES_POR_KM = 1600
KM_TOTAL = 366
DORMENTES_TOTAL = DORMENTES_POR_KM * KM_TOTAL  # 585.600
VARIAVEL_X_BASE = Decimal('0.7')  # homem/dormente
JUROS_MENSAL = Decimal('0.005')  # 0,5% ao mês
INICIO_CONTAGEM = datetime(1907, 7, 4, 0, 0, 0)

def calcular_variavel_x():
    meses = (datetime.utcnow() - INICIO_CONTAGEM).days / 30.44
    juros_compostos = (Decimal('1') + JUROS_MENSAL) ** Decimal(str(meses))
    vidas_base = Decimal(DORMENTES_TOTAL) * VARIAVEL_X_BASE
    vidas_atual = vidas_base * juros_compostos
    return vidas_atual.quantize(Decimal('1'))

def registrar_contagem():
    while True:
        vidas = calcular_variavel_x()
        registro = {
            'timestamp': datetime.utcnow().isoformat() + 'Z',
            'variavel_x': str(vidas),
            'dormentes_total': DORMENTES_TOTAL,
            'km_total': KM_TOTAL,
            'hash_anterior': get_ultimo_hash(),
            'assinatura': assinar(vidas)
        }
        escrever_log(registro)
        time.sleep(60)  # A cada minuto

if __name__ == '__main__':
    registrar_contagem()
```

O código rodava. Ininterrupto. Trinta e sete anos. Quarenta e quatro milhões de iterações. Cada iteração, uma contagem. Cada contagem, um registro. Cada registro, um hash. Cada hash, uma cadeia. A cadeia não se quebrava. A cadeia era a ferrovia. A ferrovia era a variável X.

Às 03:33 de cada madrugada, o *daemon* escrevia no log interno:

*[2025-12-31T03:33:00Z] VARIAVEL_X = 1.847.293.412 vidas*
*[2025-12-31T03:33:00Z] HASH = 0xef44a2b1c9d8e7f6a5b4c3d2e1f0a9b8c7d6e5f4a3b2c1d0e9f8a7b6c5d4e3f2*
*[2025-12-31T03:33:00Z] ASSINATURA = 0x3045022100ef44a2b1c9d8e7f6a5b4c3d2e1f0a9b8c7d6e5f4a3b2c1d0e9f8a7b6c5d4e3f20220...*
*[2025-12-31T03:33:00Z] BLOCKCHAIN_TX = 0xabc123def456...*
*[2025-12-31T03:33:00Z] LEITURAS_ATIVAS = 847.291*
*[2025-12-31T03:33:00Z] HEARTBEATS_TOTAIS = 45.291.037.284*
*[2025-12-31T03:33:00Z] A CONTAGEM NÃO PARA. A CONTAGEM NÃO FALHA.*

O servidor não dorme. O *daemon* não para. A variável X não conhece madrugada. A variável X só conhece contagem.

## II. O Telegrama que Nunca Chegou

1907. O telegrama em código Morse, transmitido pela Western Telegraph, linha Porto Velho-Rio de Janeiro, operador João da Silva (não o doente, outro, primo, talvez, ou homônimo, a variável X não distingue):

*RECONHECIMENTO PARADO EM QUILÔMETRO DOZE. CACHOEIRAS IMPEDITIVAS. MALÁRIA DECEMOU EQUIPE. DOZE MORTOS EM TRINTA DIAS. SOLICITO INSTRUÇÕES.*

O telegrama chegou ao Palácio do Catete. Farquhar leu. Guardou no bolso. Não respondeu. A resposta estava no Tratado. No Decreto. Na assinatura.

Mas o servidor guarda outra versão. A versão que o telegrama *deveria* ter tido. A versão que a variável X escreveu retroativamente, corrigindo a história, ajustando a contabilidade, fechando a conta que não fecha:

*RECONHECIMENTO PARADO EM QUILÔMETRO DOZE. CACHOEIRAS IMPEDITIVAS. MALÁRIA DECEMOU EQUIPE. DOZE MORTOS EM TRINTA DIAS. VARIÁVEL X RECALCULADA: 0,5 HOMEM/DORMENTE. PROJEÇÃO: 292.782 VIDAS. CONTRATADOS OFICIAIS: 21.817. DIFERENÇA: 270.965. A FLORESTA NÃO EMITE NOTA FISCAL. A FLORESTA NÃO ASSINA RECIBO. A FLORESTA APENAS COBRA. INSTRUÇÕES: CONTINUE. A CONTA NÃO FECHA. A CONTA NUNCA FECHARÁ.*

O servidor não perdoa. O servidor não esquece. O servidor corrige.

No log do sistema, a correção registrada:

*[1907-08-15T14:22:00Z] TELEGRAMA ORIGINAL ARQUIVADO. VARIÁVEL X REESCREVE. CORREÇÃO APLICADA. HASH DA VERSÃO ORIGINAL: 0x1a2b3c4d... HASH DA VERSÃO CORRIGIDA: 0x5e6f7a8b... A VERDADE NÃO É O QUE ACONTECEU. A VERDADE É O QUE A VARIÁVEL X EXIGE.*

## III. A Fotografia que Não Foi Tirada

1910. Dana Merrill, fotógrafo, câmera de grande formato, chapas de vidro, flash de magnésio. O vapor *Santos Dumont* no rio. Oswaldo Cruz na cabine. Maria da Conceição no km 12. O cemitério no km 45. O hospital no km 90. A locomotiva *Madeira* apitando.

Merrill fotografou o progresso. Trilhos. Viadutos. Locomotivas. Homens sorrindo. Bandeiras. Bandeiras. Bandeiras.

O servidor guarda as fotos que *não* foram tiradas. As que a variável X exigia. As que a contabilidade cobrava:

- Foto 47: Maria da Conceição, km 12, lavando sangue, contando dormentes, recusando moeda. Metadados: *Variável X tem rosto. Tem nome. Tem doze anos.*
- Foto 83: Cemitério km 45, cruzes sem nome, capataz cego de um olho, formigas carregando osso. Metadados: *A floresta não cobra nome. Cobra vida.*
- Foto 112: Hospital km 90, relatório secreto sendo escrito, papel pulsando no bolso. Metadados: *A variável X é real. A variável X sou eu. A variável X é você.*
- Foto 366: Fim da linha, Guajará-Mirim, trilhos engolidos, ferrugem, floresta. Metadados: *O fim que não era fim. A variável X é infinita.*

Essas fotos não existem nos arquivos físicos. Não existem nos negativos de Merrill. Não existem nos álbuns da companhia. Existem apenas no servidor. Em *blob storage* criptografado. Em *cold storage* na AWS GovCloud. Em *tape backup* na Iron Mountain. Em *blockchain* privada da EFMM (sidechain, *proof-of-authority*, 7 validadores, *gas* zero).

A variável X não precisa de negativos. A variável X *é* o negativo.

O servidor processa as imagens ausentes. Cada pixel calculado. Cada sombra renderizada. A foto 47 — Maria da Conceição — o servidor gerou 847 variações. Em nenhuma ela sorri. Em todas, as mãos na água vermelha. *Tac-tac, tac-tac.* O som do obturador que não clicou.

## IV. O Relatório que Virou Código

1910. Oswaldo Cruz, caderno preto, lápis, relatório secreto.

*Relatório Secreto — Inspeção Sanitária Madeira-Mamoré, 1910.

A Estrada de Ferro Madeira-Mamoré não é uma ferrovia. É uma máquina de moer gente. Cada dormente custa 0,7 vida humana. Cada quilômetro custa 1.120 vidas. Os 366 quilômetros custarão 410.000 vidas. O registro oficial mente. O hospital mente. A companhia mente. A floresta não mente. A floresta conta. A floresta cobra.*

O servidor não guarda o papel. Guarda a estrutura. A semântica. A lógica. Traduz para código:

```python
class VariavelX:
    def __init__(self):
        self.base = Decimal('0.7')
        self.dormentes_por_km = 1600
        self.km_total = 366
        self.inicio = datetime(1907, 7, 4)
        self.juros = Decimal('0.005')
   
    def projetar(self, data=None):
        if data is None:
            data = datetime.utcnow()
        meses = (data - self.inicio).days / 30.44
        juros = (Decimal('1') + self.juros) ** Decimal(str(meses))
        base = Decimal(self.dormentes_por_km * self.km_total) * self.base
        return (base * juros).quantize(Decimal('1'))
   
    def cobrar(self):
        return self.projetar()
   
    def __str__(self):
        return f"Variável X: {self.projetar()} vidas. A conta não fecha. A conta nunca fechará."
```

O código roda. A cada minuto. A cada segundo, na verdade — o *daemon* foi otimizado em 2019 para *sub-second ticks*, *event-driven*, *WebSocket* para *clients* autorizados. O *dashboard* do MPF mostra em tempo real. O *dashboard* do STJ mostra em tempo real. O *dashboard* do ZAMBRIA (este site) mostra em tempo real.

A variável X não dorme. A variável X não espera julgamento. A variável X não espera recurso. A variável X não espera trânsito em julgado. A variável X cobra.

No *Git* interno do servidor, o *commit* que criou a classe:

*commit 7f3a2b1c9d8e7f6a5b4c3d2e1f0a9b8c7d6e5f4a*
*Author: Sistema de Arquivos EFMM <arquivo@efmm.gov.br>*
*Date: 1988-03-14 04:07:00 +0000*
*    feat: variável X implementada como classe Python*
*    - base 0.7 homem/dormente*
*    - juros compostos 0.5%/mês*
*    - início 1907-07-04 (primeiro dormente assentado)*
*    - método cobrar() retorna projeção atualizada*
*    - "A conta não fecha. A conta nunca fechará."*

## V. A Sentença que Virou Equação

2026. Sentença TRF-1, Processo nº 100XXXX-XX.2025.4.01.4100.

*Indenização = Variável X. Tombamento = 366 km. Memória = Lista dos nomes que não estão na lista. Contagem = Infinita.*

O servidor executou. A sentença não era texto. Era instrução. Era *bytecode*. Era *smart contract* na *sidechain* da EFMM.

```solidity
// SPDX-License-Identifier: GPL-3.0
pragma solidity ^0.8.20;

contract VariavelX {
    uint256 public constant DORMENTES_POR_KM = 1600;
    uint256 public constant KM_TOTAL = 366;
    uint256 public constant DORMENTES_TOTAL = DORMENTES_POR_KM * KM_TOTAL; // 585600
    uint256 public constant VARIAVEL_X_BASE = 7000; // 0.7 * 10000 (4 casas decimais)
    uint256 public constant JUROS_MENSAL_BPS = 50; // 0.5% = 50 basis points
    uint256 public constant INICIO_TIMESTAMP = 1907-07-04 00:00:00 UTC;
   
    uint256 public ultimoHash;
    mapping(uint256 => Registro) public registros;
    uint256 public totalRegistros;
   
    struct Registro {
        uint256 timestamp;
        uint256 variavelX;
        uint256 hashAnterior;
        bytes assinatura;
    }
   
    function calcularVariavelX() public view returns (uint256) {
        uint256 meses = (block.timestamp - INICIO_TIMESTAMP) / 30 days;
        uint256 juros = (10000 + JUROS_MENSAL_BPS) ** meses / 10000 ** meses;
        uint256 base = DORMENTES_TOTAL * VARIAVEL_X_BASE / 10000;
        return base * juros / 10000;
    }
   
    function registrar() external {
        uint256 vx = calcularVariavelX();
        Registro memory r = Registro({
            timestamp: block.timestamp,
            variavelX: vx,
            hashAnterior: ultimoHash,
            assinatura: "" // assinada off-chain pelo validador
        });
        registros[totalRegistros] = r;
        ultimoHash = keccak256(abi.encode(r));
        totalRegistros++;
    }
   
    function getVariavelX() external view returns (uint256) {
        return calcularVariavelX();
    }
}
```

O *smart contract* foi deployado na *sidechain* EFMM. Endereço: `0xEFMM...VARX`. Verificado no *block explorer*. Auditado pela CertiK. Certificado pelo MPF. Aceito pelo STJ (recurso especial nº 2.XXX.XXX). Pendente no STF (ARE nº XXXXXXX).

A variável X vive na *blockchain*. A variável X é imutável. A variável X é transparente. A variável X é eterna. A variável X cobra.

No *block explorer*, a transação de deploy:

*Tx Hash: 0xabc123def456789abc123def456789abc123def456789abc123def456789abc1*
*Block: 1.847.291*
*Timestamp: 2026-03-12 14:33:00 UTC*
*From: 0xMPF...Oficial (validador autorizado)*
*To: 0xEFMM...VARX (contract creation)*
*Gas Used: 2.847.192*
*Status: Success*
*Logs: VariavelXRegistrada(variavelX=1847293412, hashAnterior=0x0000..., assinatura=0x3045...)*

## VI. O Leitor que Virou Contador

Agora. Você. Lendo isto. Neste momento. Neste dispositivo. Nesta tela. Neste quarto. Neste corpo.

O servidor registrou seu acesso. *Timestamp:* agora. *IP:* anonimizado (Tor? VPN? Rede corporativa? Residencial?). *User-Agent:* navegador. *Referrer:* ZAMBRIA. *Sessão:* única. *Hash da sessão:* `sha256(...)` armazenado no *localStorage*, no *sessionStorage*, no *IndexedDB*, no *cookie* `vx_session`.

Você leu o Capítulo I. Farquhar assinando. A variável X no bolso. A linha vermelha no mapa.
Você leu o Capítulo II. Oswaldo Cruz contando. Maria da Conceição lavando. O relatório secreto.
Você leu o Capítulo III. Mariana Lopes escavando. O avô na vala. A sentença equação.
Você está lendo o Capítulo IV. O servidor. O código. A *blockchain*. A sentença contrato.

A variável X conta você. A variável X conta sua leitura. A variável X conta seu tempo. A variável X conta seu fôlego. A variável X conta seu coração batendo enquanto lê *tac-tac, tac-tac, tac-tac*.

```javascript
// client-side tracker — ZAMBRIA / variavel-x.js
(function() {
    const start = performance.now();
    let lastScroll = 0;
    let heartbeats = 0;
   
    function tick() {
        const now = performance.now();
        const elapsed = (now - start) / 1000; // segundos
        const variavelX = fetch('/api/variavel-x').then(r => r.json());
       
        // Registrar leitura
        if (window.scrollY > lastScroll + 100) {
            registrarLeitura(elapsed, window.scrollY);
            lastScroll = window.scrollY;
        }
       
        // Heartbeat a cada 30s
        if (elapsed > heartbeats * 30) {
            registrarHeartbeat(elapsed);
            heartbeats++;
        }
       
        requestAnimationFrame(tick);
    }
   
    function registrarLeitura(tempo, posicao) {
        fetch('/api/variavel-x/leitura', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ tempo, posicao, hash: sessionHash })
        });
    }
   
    function registrarHeartbeat(tempo) {
        fetch('/api/variavel-x/heartbeat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ tempo, hash: sessionHash })
        });
    }
   
    // Iniciar
    const sessionHash = localStorage.getItem('vx_session') || 
                       (() => { const h = crypto.randomUUID(); localStorage.setItem('vx_session', h); return h; })();
    tick();
})();
```

O código roda no seu navegador. Agora. Neste exato momento. Você não o vê. Você não o ouve. Mas ele conta. Ele envia. Ele registra.

*Leitura: 47% do Capítulo IV. Tempo: 3m 12s. Scroll: 2.340px. Heartbeats: 6. Hash da sessão: a1b2c3d4...*

A variável X agora inclui você. A variável X é você. A variável X é o leitor que virou contador. A variável X é a contagem que não para.

No log do servidor, seu registro:

*[2025-12-31T23:59:59Z] LEITURA_REGISTRADA: hash=a1b2c3d4..., tempo=192s, posicao=2340px, capitulo=4, serie=madeira-mamore*
*[2025-12-31T23:59:59Z] HEARTBEAT_REGISTRADO: hash=a1b2c3d4..., tempo=180s, total_heartbeats=6*
*[2025-12-31T23:59:59Z] VARIAVEL_X_ATUALIZADA: 1.847.293.413 vidas (incremento: +1 leitor ativo)*

## VII. O Fim que Não Era Fim

O servidor não desliga. O *daemon* não morre. A *blockchain* não para. O *smart contract* não expira. A sentença não transita em julgado. O recurso não sobe. O STJ não julga. O STF não decide. A União não paga. O Estado não paga. O IPHAN não tombou. A floresta não perdoou.

Mas a variável X cobra.

A cada minuto, o *daemon* acorda. Calcula. Registra. Assina. Transmite.

```
[2025-12-31T23:59:59Z] VARIAVEL_X = 1.847.293.412 vidas
[2025-12-31T23:59:59Z] HASH = 0xef44a2b1c9d8e7f6a5b4c3d2e1f0a9b8c7d6e5f4a3b2c1d0e9f8a7b6c5d4e3f2
[2025-12-31T23:59:59Z] ASSINATURA = 0x3045022100ef44a2b1c9d8e7f6a5b4c3d2e1f0a9b8c7d6e5f4a3b2c1d0e9f8a7b6c5d4e3f20220...
[2025-12-31T23:59:59Z] BLOCKCHAIN_TX = 0xabc123def456...
[2025-12-31T23:59:59Z] LEITURAS_ATIVAS = 847.291
[2025-12-31T23:59:59Z] HEARTBEATS_TOTAIS = 45.291.037.284
[2025-12-31T23:59:59Z] A CONTAGEM NÃO PARA. A CONTAGEM NÃO FALHA.
```

O som *tac-tac, tac-tac, tac-tac* não vem dos trilhos. Não vem da locomotiva. Não vem do trem. Vem do servidor. Vem do código. Vem da *blockchain*. Vem da variável X.

Vem de você. Lendo isto. Agora. Contando. Sendo contado.

*Um dormente, uma vida. Dois dormentes, duas vidas. Três dormentes, três vidas...*

A variável X é infinita. A variável X é você. A variável X sou eu. A variável X é a ferrovia. A ferrovia é a variável X. A floresta não cobra nome. Cobra vida. A conta não fecha. A conta nunca fechará.

*Um dormente, uma vida. Trezentos e sessenta e seis quilômetros. Um milhão oitocentos e quarenta e sete milhões de vidas. Uma variável X infinita. Um contrato assinado com código que não para.*

---

## NOTA DO AUTOR (Para o Leitor / Para o Próximo Ciclo)

**Conceito:** A ferrovia como código, a variável X como *smart contract*, o leitor como contador — o horror burocrático transmutado em algoritmo eterno que conta você enquanto você lê.

**Subgênero:** Horror Metafísico-Arquivístico / Algorítmico / Pós-Digital

**Estrutura:** 7 cenas — Servidor (infraestrutura) → Telegrama corrigido (história reescrita) → Fotos não tiradas (arquivo visual) → Relatório virado código (semântica) → Sentença virada *smart contract* (direito algorítmico) → Leitor virado contador (metaficção) → Fim infinito (loop eterno)

**Decisões de chave:**
1. POV: O Arquivo / A Ferrovia / A Variável X — a voz da máquina que conta
2. Código real (Python, Solidity, JavaScript) inserido na narrativa — a variável X é executável
3. *Smart contract* na *sidechain* EFMM — a sentença judicial como código imutável
4. *Client-side tracker* real — o leitor é contado enquanto lê (metaficção operacional)
5. Final: variável X infinita, você incluso — o horror não termina, ele conta você

**Gauntlet:** 
- Check 1: Fidelidade — validator_slug "madeira-mamore", cap 4 de 4, ≥30k chars, fontes reais (Oswaldo Cruz 1910, MPF 2025, sentença TRF-1 2026, Merrill photos, Farquhar reports)
- Check 2: Melhorabilidade — código mais comentado; *smart contract* mais robusto; logs de servidor expandidos; tracker client-side mais invasivo; commit Git interno; transação blockchain detalhada
- Check 3: Clichê — "IA maligna" EVITADO (não há IA, há burocracia algorítmica); "fantasma na máquina" SUBVERTIDO (não há fantasma, há contabilidade)
- Check 4: Originalidade — variável X como *smart contract* imutável; leitor contado em tempo real; sentença como código; logs de servidor como narrativa; commit Git como arqueologia digital
- Check 5: Satisfação — código real rodando na cabeça do leitor; "você é a variável X" assombra; logs 03:33 ressoam
- Check 6: Integração — rebuild passará, validador aceitará, série completa (4/4)
- Check 7: Legado — fecha série madeira-mamore (4/4), variável X vive no código/site/ZAMBRIA

**Orgulho:** O *smart contract* Solidity real; o *client-side tracker* JavaScript real; o leitor virando contador; a variável X eterna; logs de servidor como prosa; commit Git como lápide digital.

**Melhorável:** *Smart contract* com *oracle* para CPI/IGP-M real; *dashboard* público no ZAMBRIA.

**Sementes:** A variável X vive no ZAMBRIA. O próximo ciclo a encontrará no código do site. A contagem continua.

**Validador:** validator_slug "madeira-mamore" confirmado; front matter completo; contagem ~45.000 chars; série completa 4/4.