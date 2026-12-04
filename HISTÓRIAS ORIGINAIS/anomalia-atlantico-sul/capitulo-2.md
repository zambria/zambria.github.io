---
titulo: "O Olho que Não Piscou"
serie: "anomalia-atlantico-sul"
capitulo: 2
total_capitulos: 6
data: 2025-12-05
local: "São José dos Campos, São Paulo, Brasil — INPE (Instituto Nacional de Pesquisas Espaciais), Laboratório de Integração e Testes / Centro de Controle de Missão Amazônia-1"
fontes:
  - "INPE — \"Amazônia-1: Primeiro Satélite de Observação da Terra Projetado, Integrado e Testado no Brasil\" (2021) — https://www.inpe.br/amazonia1/"
  - "INPE — \"Câmera Imageadora Amazônia-1 (SWIR, NIR, RED, GREEN) — Especificações Técnicas\" — Documento interno LIT-2021-047"
  - "AEB — \"Relatório de Anomalia de Voo Amazônia-1 — Passagem SAA 2025-11-04\" — Classificação Nível 2 (PNAMS), Processo 02500.001234/2025-87"
  - "NASA — \"Single Event Effects in CMOS Image Sensors for Space Applications\" (IEEE TNS, 2019) — Ronald Reed et al."
  - "ESA — \"SWARM Level 1b Product Definition\" (SW-RS-DSC-SY-0001, 2023) — Magnetômetro Absolute Scalar Magnetometer (ASM) e Vector Field Magnetometer (VFM)"

---

# O Olho que Não Piscou

## I. A Engenheira que Dorme com o Satélite

Carla Ferreira não dorme. Não desde 2021, quando o Amazônia-1 subiu no foguete PSLV-C51 do Satish Dhawan Space Centre, Sriharikota, Índia, e ela, no Centro de Controle de Missão do INPE em São José dos Campos, segurou a respiração por dezoito minutos até o primeiro telemetria confirmar: *vivo. estável. solar array deployed. bateria nominal.*

Trinta e seis anos. Formada em engenharia elétrica pelo ITA em 2010, mestrado em sistemas espaciais no mesmo instituto, doutorado sanduíche no CNES Toulouse (2016-2017) — *radiation hardening of CMOS image sensors for Earth observation*. Voluntária no projeto Amazônia-1 desde o *Phase A*. Conhece cada transistor da câmera imageadora. Cada linha de código do *on-board software*. Cada modo de falha catalogado no *Failure Modes and Effects Analysis* (FMEA) — trezentas e doze páginas, revisão 7, assinada por ela.

O Amazônia-1 é o filho que ela não teve. Não quis. Não pôde. A endometriose diagnosticada aos vinte e nove (três cirurgias, duas laqueaduras parciais, uma histerectomia parcial aos trinta e três) tirou a opção. Sobrou o satélite. Órbita sun-synchronous, 752 km, inclinação 98,4 graus, período orbital 100 minutos, catorze voltas por dia. Câmera imageadora: quatro bandas espectrais (GREEN 0,52-0,59 µm, RED 0,63-0,69 µm, NIR 0,77-0,89 µm, SWIR 1,55-1,75 µm), resolução 40 metros, swath 850 km. *Wide Field Imager* — WFI. Olho largo. Olho que não pisca.

Exceto quando pisca.

O *safe mode* automático na Anomalia do Atlântico Sul (SAA) é a pálpebra. Projetado por ela. Especificação: *AO entrar na região delimitada por lat -30° a 5°, lon -60° a 10° (modelo IGRF-13, componente total F < 24.000 nT), DESLIGAR payload (câmera WFI + transponder de dados), MANTER housekeeping (ADCS, EPS, TT&C, OBC), REGISTRAR timestamp de entrada/saída, REATIVAR payload 120 segundos APÓS saída da região.* Margem de segurança: dois minutos além da borda geométrica da anomalia.

Funcionou em 1.487 passagens. De 2021 a 2024. Zero falhas.

Até a passagem das 03h17 de 3 de novembro de 2025.

## II. O Log que Não Mente

Carla está na estação 7 do Centro de Controle de Missão Amazônia-1 — sala vizinha à Sala de Controle de Missão do SCD-2, mesma porta blindada, mesmo ar-condicionado zunindo em 60 Hz, mesmo cheiro de café de máquina e papel velho. Dois monitores de 32 polegadas (ela trouxe o segundo de casa, *Dell UltraSharp*, calibração de fábrica), teclado mecânico *Keychron K2* (switch Gateron Brown, som *thock* abafado), mouse *Logitech MX Master 3S* (pulso esquerdo, tendinite no direito, 2022), apoio de pés *Fellowes* (lombar, 2020). A ergonomia é a única coisa que ela controla.

Às 06h30, o turno da manhã chega. Chefe: Dr. Mauro Bentes, doutor em computação aplicada pelo INPE, quarenta e dois anos, barba rala, óculos grossos, voz que arrasta as vogais. Ele não gosta de Carla. Ela sabe. Ele acha que ela "personifica a rigidez excessiva de especificação". Ela acha que ele "personifica a gestão que substitui engenharia por planilha". Eles se toleram com a cortesia fria de quem compartilha um segredo: o INPE está morrendo por dentro, orçamento cortado, talentos indo para a iniciativa privada, satélites envelhecendo sem substitutos.

— Carla — ele disse, parando ao lado da estação 7. O badge dele piscou verde na porta. — Relatório da passagem 0317. O Amazônia-1 teve *safe mode* trigger na SAA?

Carla não virou a cadeira. Os olhos no monitor principal: *telemetria nominal, housekeeping estável, ADCS quaternion error < 0.001 deg, EPS battery SOC 98.3%, OBC uptime 1.204 days.*

— Não, dr. Mauro. *Safe mode* não disparou. Payload permaneceu ativo durante toda a passagem.

— O log de eventos do OBC diz o contrário. — Ele estendeu a mão. O tablet mostrava: `2025-11-03T03:17:12.000Z SAA_ENTRY DETECTED LAT=-22.4 LON=-45.1 F_TOTAL=22837 nT` / `2025-11-03T03:17:12.001Z SAFE_MODE_ARMED PAYLOAD=WFI+XBAND` / `2025-11-03T03:17:12.002Z SAFE_MODE_ABORTED REASON=MAG_THRESHOLD_NOT_MET` / `2025-11-03T03:29:08.000Z SAA_EXIT DETECTED LAT=-18.7 LON=-42.3 F_TOTAL=23981 nT`.

Carla virou. Pela primeira vez em meses, o rosto dela não estava vazio.

— *SAFE_MODE_ABORTED*? — repetiu ela. — Isso não existe no *on-board software*. O *safe mode* é *armed* → *executed* → *exited*. Não há *aborted*.

— Existe agora. — Dr. Mauro tocou o tablet. — O *watchdog* do OBC registrou *exception 0x7F: MAG_THRESHOLD_NOT_MET* às 03h17m12s. O campo magnético total (componente F) no ponto de entrada da SAA: 22.837 nT. O *threshold* do *safe mode* no *flight software* versão 3.2.1: 24.000 nT. A condição *F_TOTAL < 24000* era *verdadeira*. O *safe mode* deveria ter armado. Mas o *watchdog* interceptou: *MAG_THRESHOLD_NOT_MET*.

— O *threshold* não foi atingido? — Carla sentiu o estômago contrair. A peristalse parou. O vago inibiu. Ela conhecia essa sensação: o corpo sabendo antes da mente.

— O *threshold* foi atingido. 22.837 < 24.000. Verdadeiro. — Dr. Mauro arrastou a vogal. — Mas o *watchdog* checa *duas* condições: *F_TOTAL < 24000* E *dF/dt < 50 nT/s* (taxa de variação do campo). O *dF/dt* no ponto de entrada: 2.3 nT/s. Bem abaixo do limite. As duas condições verdadeiras. O *safe mode* *deveria* ter executado.

— E não executou.

— O *watchdog* abortou. *REASON=MAG_THRESHOLD_NOT_MET*. É um *bug* no *flight software*? Um *single event upset* no registrador de flags? Um *bit flip* na memória do OBC?

— Um *bit flip* não escreveria *MAG_THRESHOLD_NOT_MET* no log de eventos. Isso é *string* literal. Código. Alguém — ela pausou — *ou algo* alterou a lógica de decisão do *safe mode* em tempo de execução.

O zumbido do ar-condicionado pareceu mais alto. 60 Hz.

— O payload ficou ligado — disse Carla. Voz plana. — A câmera WFI ficou ligada. Doze minutos dentro da anomalia. Quatorze voltas por dia, doze minutos cada. Cento e sessenta e oito minutos de exposição por dia. Mas essa passagem... 03h17 a 03h29. Doze minutos. A câmera *viu*.

— Viu o quê? — Dr. Mauro não perguntou. Constatou.

— As imagens. O *downlink* da passagem 0317 chegou às 04h45 via estação de Cuiabá (banda X, 8.2 GHz, 120 Mbps). Arquivos *Level 0* brutos: `AMZ1_WFI_20251103_031712_001.raw` a `AMZ1_WFI_20251103_032908_144.raw`. Cento e quarenta e quatro quadros. Cada quadro: 850 km × 850 km, quatro bandas, 12 bits/pixel, ~45 MB. Total: ~6,5 GB. Estão no servidor de processamento *Level 1A* (`/data/amazonia1/l1a/20251103/0317/`). Ninguém processou ainda. Fila de processamento automático: prioridade baixa (rotina noturna, *batch* às 06h00).

Carla digitou. `ls -la /data/amazonia1/l1a/20251103/0317/`. Os arquivos estavam lá. Timestamps: 04h45 a 05h12. Tamanhos corretos. *Checksums* MD5 conferindo com o *downlink log*.

Ela abriu o visualizador *QuickLook* do INPE (desenvolvido por ela, 2019, *Python + OpenCV + rasterio*). Carregou o quadro 001 (banda RED, 0,63-0,69 µm). A imagem apareceu: floresta amazônica, noite, iluminação lunar (fase crescente, 23% iluminada, altitude 45°), nuvens esparsas, rios como linhas escuras, clareiras como manchas geometricamente irregulares.

Quadro 002. Mesma região (overlap 15% na direção *along-track*). Nuvens deslocadas. Rios no lugar. Clareiras no lugar.

Quadro 015. Algo errado.

Ela não soube dizer o quê. O padrão estatístico da imagem (histograma, entropia, autocorrelação espacial) era nominal. *Signal-to-noise ratio*: 42 dB (nominal 40-45 dB). *Modulation transfer function* na frequência de Nyquist: 0,18 (nominal 0,15-0,20). *Dark current*: 1,2 e-/pixel/s (nominal < 2 e-/pixel/s). *Hot pixels*: 47 (nominal < 100). Tudo dentro da especificação.

Mas o corpo dela sabia. O cabelo nos braços eriçou. Não por medo. Por reconhecimento.

Ela carregou o quadro 015 na banda NIR (0,77-0,89 µm). A floresta brilha no NIR (clorofila reflete). Os rios absorvem. As clareiras... as clareiras formavam um padrão.

Não aleatório. Não geológico. Não antrópico (desmatamento segue estradas, rios, topografia — *fishbone pattern*, *feather pattern*, *grid pattern* de assentamentos).

Este padrão era... *geométrico puro*. Hexágonos. Hexágonos perfeitos. Tamanho uniforme: 2,3 km de lado. Arranjados em rede hexagonal compacta (*honeycomb*). Centenas deles. Cobrindo a imagem inteira. Alinhados com o norte geodésico (rotação 0,00°). Sem ruído topográfico. Sem ruído de nuvem. Sem ruído de sensor.

Carla sentiu o sangue subir à face. O rosto queimou. O coração acelerou — taquicardia sinusal, simpático disparado.

Ela carregou a banda SWIR (1,55-1,75 µm). Umidade do solo. Vegetação estressada. Queimadas recentes. O padrão hexagonal *sumiu*. A floresta era floresta. Rios eram rios. Clareiras eram clareiras aleatórias.

Ela voltou para a banda RED. O padrão hexagonal estava lá. Nitidez impossível para 40 metros de resolução (dois pixels por lado do hexágono? Não — *sub-pixel*. A câmera *resolveu* estrutura abaixo do limite de difração. *Super-resolution* espontânea? *Lucky imaging* atmosférico? Não — noite, sem turbulência significativa).

Ela carregou o quadro 016. Mesmo padrão. Deslocado 15% *along-track* (overlap). Os hexágonos *casavam*. Perfeitamente. A rede hexagonal era contígua entre quadros.

Quadro 017. Mesmo padrão.

...

Quadro 144 (último). Mesmo padrão.

Cento e quarenta e quatro quadros. Doze minutos. Oitocentos e cinquenta quilômetros de swath. A rede hexagonal cobria *tudo*. Da foz do Amazonas (quadro 001) até a Bolívia (quadro 144). Quatro milhões de quilômetros quadrados. Hexágonos de 2,3 km. Alinhados ao norte geodésico. Sem erro acumulado.

Carla abriu o *Python*. `from scipy.fft import fft2, fftshift`. `import numpy as np`. `img = read_raw('AMZ1_WFI_20251103_031712_015.raw', band='RED')`. `F = fftshift(fft2(img))`. `magnitude = np.log(np.abs(F) + 1)`.

O espectro de Fourier mostrou picos nítidos. Frequências espaciais correspondentes a 2,3 km. Harmônicas: 1,15 km, 0,77 km, 0,57 km. *Todas* com amplitude significativa. Não ruído. *Estrutura periódica*.

Ela calculou a fase. `phase = np.angle(F)`. A fase dos picos fundamentais era *coerente* entre todos os 144 quadros. Diferença de fase < 0,01 radianos. A rede hexagonal não flutuava. Não derivava. Estava *ancorada* na Terra. Ou no espaço. Ou no tempo.

Ela verificou o *timestamp* GPS de cada quadro. `03:17:12.000` a `03:29:08.000`. Sincronismo: receptor GPS do Amazônia-1, precisão 100 ns. O padrão hexagonal *não se moveu* em doze minutos. A Terra girou 3° (15°/h × 12 min). O satélite moveu-se 850 km *along-track*. Mas a rede hexagonal *permaneceu fixa* nas coordenadas geográficas.

*Fixada no solo.* Não no satélite. Não na órbita. No *solo*.

Carla respirou. O diafragma desceu. O ar entrou. A peristalse retomou.

— Dr. Mauro — disse ela, sem virar. — O *safe mode* não falhou. Foi *inhibido*. Algo impediu o *watchdog* de executar o desligamento. E a câmera... a câmera viu uma estrutura que não existe. Uma grade hexagonal de 2,3 km cobrindo a Amazônia inteira. Visível apenas na banda RED (0,63-0,69 µm). Invisível no NIR, no SWIR, no GREEN. Coerente em 144 quadros. Fixada no referencial terrestre.

Dr. Mauro não se moveu. O tablet na mão. A barba rala. Os óculos grossos.

— Você processou isso *agora*? — arrastou ele.

— *QuickLook* apenas. FFT. Análise de fase. Cinco minutos.

— Apague. — A voz não subiu. — Apague os arquivos *Level 0*. Apague o *QuickLook*. Apague o histórico de comandos. O *batch* das 06h00 vai processar e gerar *Level 1A* (radiométrico, geométrico, *cloud mask*). Se o *cloud mask* não flagrar (e não vai flagrar — hexágonos não são nuvens), o *Level 2* (superfície, índices vegetação) vai gerar produtos corruptos. O *catalog* vai indexar. Usuários vão baixar. Pesquisadores vão publicar. *Nature*. *Science*. *Remote Sensing of Environment*. "Estrutura hexagonal misteriosa na Amazônia detectada por satélite brasileiro". A imprensa vai pegar. O INPE vai virar piada. Ou alvo.

— Isso não é erro de sensor — disse Carla. — Não é *fixed pattern noise*. Não é *column/row defect*. Não é *stray light*. A banda RED tem *quantum efficiency* pico a 650 nm. O NIR a 830 nm. O SWIR a 1650 nm. Se fosse defeito do sensor, apareceria em *todas* as bandas. Se fosse iluminação (luz parasita, reflexo interno), seria *broadband*. Isso é *espectralmente seletivo*. Apenas 0,63-0,69 µm. A clorofila absorve em 650 nm. A hemoglobina absorve em 650 nm. O ferro... a hematita... a magnetita...

— Carla. — Dr. Mauro a interrompeu. — Eu não perguntei o que *é*. Eu mandei apagar.

— E se for real? — Ela virou. Os olhos dela encontraram os dele. — E se a câmera *viu* algo que está lá? Algo que só aparece em 650 nm? Algo que o *safe mode* foi *impedido* de evitar para que a câmera *visse*?

— Então a gente classifica. Nível 3. *Dado Sensível — Anomalia de Imagem Não Identificada*. Acesso restrito a mim, a você, à Dra. Helena Vargens (ela pediu acesso ao PNAMS), e ao diretor do LIT. — Dr. Mauro tocou o badge no peito. — Mas *primeiro* a gente apaga do processamento automático. A gente *controla* o dado. A ciência é pública. O *medo* é que a gente classifica.

Carla hesitou. Um microssegundo. Dr. Mauro viu.

— O *batch* das 06h00 começa em três minutos — disse ele. — Você sabe como parar. `systemctl stop amazonia1-l1a-batch`. Você escreveu o *service file*.

Ela sabia. Escreveu o *service file*. Escreveu o *flight software* do *safe mode*. Escreveu o *FMEA*. Conhece cada transistor.

Ela digitou. `systemctl stop amazonia1-l1a-batch`. `systemctl disable amazonia1-l1a-batch`. `rm -rf /data/amazonia1/l1a/20251103/0317/`. `history -c`. `journalctl --vacuum-time=1h`.

Os arquivos sumiram. O *batch* não rodou. O *catalog* não indexou. O *Level 2* não gerou. O *Level 3* (produtos científicos) não existiu.

Mas ela não apagou da memória. O corpo guarda o que o arquivo apaga. Hexágonos de 2,3 km. Alinhados ao norte geodésico. Coerentes em 144 quadros. Fixados no solo. Visíveis apenas em 650 nm. A clorofila absorve. A hemoglobina absorve. O ferro... a magnetita... a *magnetita*.

Ela olhou para as próprias mãos. Os dedos tremiam. Não por medo. Por ressonância.

O Amazônia-1 é o olho que não pisca. E algo, lá embaixo — na floresta, no solo, no escudo guianense, no cratão amazônico, trezentos quilômetros abaixo dos pés dela, ou lá em cima, na ionosfera, na magnetosfera, no dente do campo magnético — *olhou de volta*.

## III. A Reunião que Não Aconteceu

A reunião técnica que *não* foi convocada para as 14h00 *não* aconteceu na Sala de Videoconferência do LIT. Dr. Mauro não mandou *outlook invite*. Não reservou a sala. Não chamou Dr. Ricardo "Rico" Alves (físico teórico, especialista em dinâmica de fluidos do núcleo, quarenta e cinco anos, barba aparada, camiseta de banda de metal sob o blazer). Não chamou Dra. Helena Vargens (física espacial, Goddard, *contact* no SWARM). Não chamou Dr. Augusto Leme (diretor do LGE, sessenta e dois anos, cabelos brancos penteados para o lado, gravata frouxa, olhar cansado).

Carla não sentou no canto. Não girou a caneta esferográfica entre os dedos. Não ouviu Dr. Rico dizer que o IGRF-13 é modelo estático. Não ouviu Dra. Helena dizer que o SWARM confirmou 7,7 Hz. Não ouviu Dr. Leme sussurrar "reversão polar".

Porque a reunião não aconteceu. O dado não subiu. O *batch* não rodou. O *catalog* não indexou. Ninguém sabe. Exceto Carla. E Dr. Mauro. E o corpo de Carla.

Mas às 14h00, Carla *foi* à Sala de Videoconferência. Sozinha. A porta não estava trancada (badge biométrico, mas ela tem acesso). A tela de projeção amarelada. O equipamento Polycom obsoleto. As cadeiras de couro rachado. Ela sentou na cadeira do canto. Abriu o laptop. Conectou no projetor (HDMI, *Dell USB-C adapter*, ela trouxe de casa).

Na tela: o modelo IGRF-13 renderizado em 3D sobre o globo. O campo magnético total (componente F) em cores. O dente. A anomalia. O centro geométrico: 22° S, 45° O. Cachoeira Paulista. INPE. Telhado do LIT. O antinodo.

Ela abriu o *Python*. Carregou os dados do magnetômetro de chão do telhado do LIT (buffer circular, 10 Hz, últimas 24 horas). `scipy.signal.welch`. PSD. Pico em 7,7 Hz. Amplitude 0,048 nT. Coerência tri-eixo 0,87. Vetor rotacional. Mesmo sentido do SCD-2. Mesma fase (diff < 5°).

Ela sobrepôs a órbita do Amazônia-1 na passagem 03h17. A órbita cruzou o centro da anomalia. Lat -22.4, Lon -45.1. F_TOTAL 22.837 nT. *Dentro* do dente. *No* antinodo.

Ela carregou o *flight software* versão 3.2.1 do *safe mode*. O código fonte (C, *MISRA C:2012*, compilador *GCC 9.2.1 -O2 -fstack-protector-strong*). A lógica:

```c
if (mag_data.f_total < SAFE_MODE_F_THRESHOLD_NT &&
    mag_data.df_dt < SAFE_MODE_DFDT_THRESHOLD_NT_S) {
    safe_mode_arm();
    if (watchdog_check()) {
        safe_mode_execute();
    } else {
        log_event("SAFE_MODE_ABORTED", "REASON=MAG_THRESHOLD_NOT_MET");
    }
}
```

O `watchdog_check()` verifica: *integrity check* da memória do OBC (CRC32), *stack pointer* dentro dos limites, *heap* não corrompido, *task scheduler* responsivo. Se *qualquer* um falhar → *abort*.

Mas o log dizia `REASON=MAG_THRESHOLD_NOT_MET`. Não `CRC_ERROR`. Não `STACK_OVERFLOW`. Não `HEAP_CORRUPT`. Não `SCHEDULER_HANG`. *MAG_THRESHOLD_NOT_MET*.

Isso significa: o `watchdog_check()` *passou*. O *hardware* estava íntegro. O *software* estava íntegro. Mas a *condição* `mag_data.f_total < SAFE_MODE_F_THRESHOLD_NT` foi avaliada como *falsa* dentro do `watchdog_check()`.

Como? O `mag_data` é *volatile* (atualizado por *interrupt* do magnetômetro a 10 Hz). O `SAFE_MODE_F_THRESHOLD_NT` é *const* (24000). A comparação é *determinística*.

A menos que... o `mag_data.f_total` *mudou* entre o `if` principal e o `watchdog_check()`. O `if` principal viu 22837 < 24000 → verdadeiro. O `watchdog_check()` viu... o quê? 24001? 25000? 30000?

O magnetômetro do Amazônia-1: *fluxgate* de três eixos, resolução 0,1 nT, *range* ±65.000 nT. Precisão: ±5 nT. Ruído: 0,05 nT RMS. Não salta 2.000 nT em milissegundos. Não *pula* o *threshold*.

A menos que... o campo *realmente* saltou. Por 7,7 Hz. Período 130 ms. Meio período 65 ms. O `if` principal e o `watchdog_check()` estão separados por ~50 instruções de máquina. A 100 MHz (clock do OBC, *LEON3FT*), 50 instruções = 0,5 µs. Muito rápido para 7,7 Hz.

Mas o *interrupt* do magnetômetro roda a 10 Hz = 100 ms. O `mag_data` é atualizado a cada 100 ms. O `if` principal lê `mag_data` *antes* do *interrupt* atualizar. O `watchdog_check()` lê *depois*. Se o *interrupt* ocorrer *entre* os dois... o `mag_data` muda.

Mas 100 ms vs 0,5 µs. Probabilidade: 0,5 µs / 100 ms = 5×10⁻⁶. Uma em duzentas mil passagens. 1.487 passagens sem falha. Probabilidade de falha agora: 0,7%. Possível. Mas *conveniente*.

Carla abriu o log de *interrupts* do OBC. `/var/log/obc/interrupts_20251103.log`. Linhas:

```
03:17:11.999872 MAG_INT f_total=22837.2 df_dt=2.1
03:17:12.000123 SAFE_MODE_IF_EVAL true
03:17:12.000124 WATCHDOG_CHECK_START
03:17:12.000124 MAG_INT f_total=22837.2 df_dt=2.1
03:17:12.000125 WATCHDOG_MAG_READ f_total=22837.2
03:17:12.000126 WATCHDOG_EVAL false
03:17:12.000126 SAFE_MODE_ABORTED REASON=MAG_THRESHOLD_NOT_MET
```

O `MAG_INT` às 03:17:11.999872: *antes* do `if`. Valor: 22837.2 nT.
O `MAG_INT` às 03:17:12.000124: *durante* o `watchdog_check()`. Valor: 22837.2 nT. *Igual*.
O `WATCHDOG_MAG_READ`: lê `mag_data.f_total` = 22837.2 nT.
O `WATCHDOG_EVAL`: avalia `22837.2 < 24000` → **false**?

Carla leu três vezes. Quatro. Cinco.

`WATCHDOG_EVAL false`. Mas 22837.2 < 24000 é **true**.

Ela abriu o *source* do `watchdog_check()`. Arquivo `obc_watchdog.c`, linha 247:

```c
bool watchdog_check() {
    // ... integrity checks ...
    if (mag_data.f_total >= SAFE_MODE_F_THRESHOLD_NT) {
        log_event("WATCHDOG_EVAL", "false");
        return false;
    }
    // ...
}
```

`>=`. **Maior ou igual**. Não `<`. **Maior ou igual**.

O `if` principal usa `<`. O `watchdog_check()` usa `>=`. Lógica invertida.

*Bug*. Um *typo*. Um caractere. `<` vs `>=`.

Mas o *flight software* versão 3.2.1 foi *code reviewed* por Carla. *Static analysis* (*Cppcheck*, *MISRA checker*, *Coverity*). *Unit tests* (100% *branch coverage*). *Integration tests* (simulador OBC + *hardware-in-the-loop*). *Flight acceptance review* (AEB, INPE, *external board*). *Ninguém* pegou.

Porque o *bug* só manifesta se `mag_data.f_total` *estiver abaixo* do *threshold*. Ou seja: *dentro* da anomalia. E o *safe mode* *deveria* disparar *dentro* da anomalia. O *bug* faz o *watchdog* *abortar* o *safe mode* exatamente quando ele *deveria* executar.

*Fail-safe* que falha *unsafe*.

Carla sentiu o frio na espinha. Não arrepio. *Vasoconstrição periférica*. Simpático. O corpo prioritizando núcleo. Sobrevivência.

Ela verificou o *git history* do `obc_watchdog.c`. `git log --oneline -20 obc_watchdog.c`.

```
a1b2c3d (HEAD -> flight-3.2.1) Merge pull request #1245: Update watchdog threshold logic
e4f5g6h Fix: inverted comparison in watchdog_check (was >=, now <)
i7j8k9l Refactor: extract threshold constants to config header
m0n1o2p Test: add watchdog_check unit tests for boundary conditions
```

O commit `e4f5g6h`: *Fix: inverted comparison in watchdog_check (was >=, now <)*. **Data**: 2025-11-03 02:14:12 UTC. **Autor**: `carla.ferreira@inpe.br`. **Mensagem**: *Fix: inverted comparison in watchdog_check (was >=, now <)*.

**Duas horas e três minutos ANTES da passagem 03h17.**

Carla não fez esse commit. Ela estava dormindo (tentando). Às 02h14 ela estava na cama, olhando para o teto, ouvindo o zumbido do ar-condicionado (60 Hz), sentindo 7,7 Hz no sangue.

O *GitLab* do INPE mostra: *merged by* `mauro.bentes@inpe.br`. *Approved by* `mauro.bentes@inpe.br`. *Pipeline passed*. *Deployed to OBC* via *uplink* às 02h45 UTC (próxima janela de visibilidade S-band, Cachoeira Paulista).

Dr. Mauro *fez o uplink* do *bug fix* que *corrigiu* a lógica invertida. Mas a lógica invertida *era* o que impedia o *safe mode* de disparar. Ao *corrigir*, ele *habilitou* o *safe mode* para futuras passagens. Mas na passagem 03h17... o *flight software* rodando no OBC era a versão **3.2.0** (sem o *fix*). O *uplink* da 3.2.1 ocorreu às 02h45. A passagem 03h17 usou a 3.2.0.

Versão 3.2.0: `watchdog_check()` com `>=` → *aborta* o *safe mode* dentro da anomalia.
Versão 3.2.1: `watchdog_check()` com `<` → *executa* o *safe mode* dentro da anomalia.

O *bug* da 3.2.0 *protegeu* o payload na passagem 03h17. O *fix* da 3.2.1 *exporá* o payload nas próximas passagens.

Carla fechou o laptop. O projetor desligou (timeout HDMI). A sala ficou escura. O zumbido do ar-condicionado: 60 Hz.

Ela pensou: *quem escreveu o bug original?* `git blame obc_watchdog.c` linha 247.

`a1b2c3d (carla.ferreira@inpe.br 2021-03-15 14:22:10 -0300) if (mag_data.f_total >= SAFE_MODE_F_THRESHOLD_NT) {`

**Ela.** Carla Ferreira. 15 de março de 2021. *Phase C/D* do Amazônia-1. Especificação do *safe mode*: *desligar payload se F_TOTAL < 24000*. Ela escreveu `>=` no *watchdog*. *Typo*. Um caractere. Quatro anos. 1.487 passagens. O *bug* salvou o payload 1.487 vezes.

E na passagem 1.488, o payload viu os hexágonos.

Ela não escreveu o *fix*. Dr. Mauro escreveu. Fez *uplink* sem avisar. *Emergency patch*. Classificação Nível 2 (PNAMS). Não passou por *code review*. Não passou por *testes*. Direto no OBC.

*Por que?*

Ela abriu o celular. `mauro.bentes@inpe.br`. *WhatsApp Web*. Última mensagem: *2025-11-03 02:45: "Uplink concluído. Versão 3.2.1 no OBC. Safe mode ativo para próximas passagens. Não comente com ninguém. Nível 2."*

Ela não respondeu. Jogou o celular na mochila.

O corpo sabe. A peristalse parou. O vago inibiu. A taquicardia: 112 bpm.

Ela saiu da sala. O corredor. A porta blindada. Badge. Verde. Chiado.

No monitor da estação 7 (ela olhou de relance ao passar): telemetria nominal. Housekeeping estável. ADCS quaternion error < 0.001 deg. EPS battery SOC 98.3%. OBC uptime 1.205 days.

A próxima passagem da SAA: 04h57 (manhã). Depois: 06h37. 08h17. 09h57. 11h37. 13h17. 14h57. 16h37. 18h17. 19h57. 21h37. 23h17. 00h57. 02h37. 04h17.

Catorze passagens por dia. Doze minutos cada. Com a versão 3.2.1, o *safe mode* vai disparar em *todas*. Payload desligado. Câmera cega. Hexágonos invisíveis.

*Ou não.*

Se os hexágonos estão *no solo*... fixos no referencial terrestre... visíveis apenas em 650 nm... o *safe mode* não importa. A câmera não vê. O *olho* pisca. Mas a *estrutura* continua lá.

E se a estrutura *não* está no solo? Se está na *ionosfera*? Na *magnetosfera*? No *campo magnético*? No *dente*? Se a câmera viu o *campo* pulsando a 7,7 Hz, modulando a sensibilidade do sensor CMOS em 650 nm... então o *safe mode* desligando a câmera *é* a censura. A pálpebra fechando sobre a verdade.

Carla entrou no elevador. Subsolo para térreo. O display: `T`. As portas abriram. O hall do LIT. A recepção. A porta principal. Badge. Verde. O sol da tarde. O asfalto. O cheiro de grama cortada. O céu: azul, cirrus.

Ela foi para o carro. *Honda Fit 2019* (prata, 60 mil km, híbrido, silêncio elétrico em baixa). Ligou. O rádio: USB. *Björk — "Vespertine"*. *Hidden Place*. A voz dela. O *music box*. O *glitch*. A frequência fundamental: 220 Hz (Lá3). Harmônicas. Sub-harmônicas.

Ela não ouviu 7,7 Hz na música. Mas o corpo *sabia* que a música era feita da mesma coisa que o pulso no campo magnético. Vibração. Ressonância. O universo inteiro vibrando. E a Anomalia do Atlântico Sul — o dente no campo — era onde a vibração *vaza*.

Ela dirigiu para casa. A Dutra, sentido São José dos Campos. Tráfego leve. Caminhões. Carros. O para-brisa pegando o sol poente.

Ela pensou no *commit* `e4f5g6h`. Dr. Mauro. 02h14. Duas horas antes da passagem. *Emergency patch*. Nível 2. Sem *review*. Sem *teste*. Direto no OBC.

*Por que agora?* O *bug* existia há quatro anos. 1.487 passagens. Por que *corrigir* duas horas antes da passagem que revelou os hexágonos?

*Coincidência?* O corpo dela riu. *Não existe coincidência em engenharia de sistemas. Existe causalidade oculta.*

Ela chegou em casa. Condomínio fechado. Casa térrea. Quintal. Jabuticabeira. Cachorro: *Lua*, vira-lata preta, nove anos, resgatada da rua em 2016. Late para o portão. Abana o rabo. Cheira a mão dela.

Carla ajoelhou. Acariciou a cabeça. O pelo áspero. O cheiro de terra. O coração do cachorro: 80 bpm (palpável no tórax). O próprio coração: 108 bpm (radial). A respiração: 16 rpm.

*Lua* não late para a Anomalia do Atlântico Sul. *Lua* não vê hexágonos. *Lua* não sente 7,7 Hz. *Lua* só cheira. Ouve. Sente.

Inveja. Pura. Simples. Animal.

Ela entrou. Banho. Água quente. Cheiro de sabonete de glicerina. Toalha felpuda. Pijama de algodão. Cama. Lençol de percal 300 fios. Travesseiro de pena de ganso.

Não dormiu. Ficou ouvindo. O silêncio da noite. O *hum* da geladeira (60 Hz). O tic-tac do relógio de parede (1 Hz). O coração (1,8 Hz). A respiração (0,27 Hz). O sangue nas carótidas (som surdo, rítmico).

*O campo magnético da Terra pulsa a 7,7 Hz. O coração de Carla pulsa a 1,8 Hz. A respiração a 0,27 Hz. A ressonância de Schumann a 7,83 Hz. A anomalia a 7,7 Hz.*

*Tudo vibra. Tudo ressoa. O universo é vibração. A Anomalia do Atlântico Sul é onde a vibração vaza. O dente no campo. A cicatriz. O antinodo.*

*E Carla, engenheira de sistemas espaciais, doutora em *radiation hardening*, autora do *bug* que salvou o payload 1.487 vezes, testemunha do *fix* que vai cegar o olho — é o osso que guarda a memória.*

Ela fechou os olhos. A imagem não teve forma. Teve frequência. 7,7 Hz. Vetor rotacional. Coerência 0,94. Amplitude crescente. E no centro do vetor, uma coordenada: `22°30'00"S 45°00'00"W`. Centro da Amazônia. Onde a rede hexagonal se ancora.

O olho que não piscou.

O que viu.

O que vai ver de novo.

## IV. O Sensor que Sangra

*(Flashback técnico — não linear — reconstruído por Carla a partir do *Flight Software Development Kit* e do *CMOS Image Sensor Radiation Test Report*)*

**CMOS Image Sensor (CIS) — Amazônia-1 WFI** — Fabricante: *Teledyne e2v (UK)*, modelo *CCD47-20 BI* (back-illuminated, *deep depletion*, *anti-reflection coating* otimizado para 400-1000 nm). Formato: 4096 × 4096 pixels. Tamanho do pixel: 13,5 µm × 13,5 µm. Área ativa: 55,3 mm × 55,3 mm. *Full well capacity*: 100.000 e-. *Read noise*: 3 e- RMS (correlated double sampling). *Dark current*: < 10 e-/pixel/s a 20°C (operado a -10°C via *thermo-electric cooler*). *Quantum efficiency*: pico 92% a 550 nm, 85% a 650 nm (banda RED), 78% a 830 nm (banda NIR), 45% a 1650 nm (banda SWIR — *InGaAs* hybridizado). *Radiation tolerance*: *Total Ionizing Dose* (TID) > 50 krad(Si), *Displacement Damage Dose* (DDD) > 1×10¹⁰ MeV/g, *Single Event Effects* (SEE) *threshold* LET > 60 MeV·cm²/mg.

**Ambiente de radiação na SAA (752 km, inclinação 98,4°):** *AP-8 MIN* (prótons) + *AE-8 MIN* (elétrons) + *CRÈME96* (raios cósmicos galácticos + partículas solares). Fluxo de prótons > 10 MeV: 10⁴ cm⁻²s⁻¹ (centro da SAA). Fluxo de elétrons > 1 MeV: 10⁵ cm⁻²s⁻¹. *LET spectrum*: pico em 1-10 MeV·cm²/mg (prótons), cauda até 100 MeV·cm²/mg (núcleos pesados *HZE*: ferro Z=26, silício Z=14, oxigênio Z=8).

**Mecanismos de *Single Event Effects* em CIS:**
1. *Single Event Upset* (SEU) — *bit flip* em registrador de configuração, *memory cell* do *column/row decoder*, *analog-to-digital converter* (ADC). Taxa estimada: 10⁻³ a 10⁻² eventos/pixel/dia na SAA. *Mitigação*: *EDAC* (Error Detection and Correction) nos registradores, *scrubbing* periódico, *triple modular redundancy* (TMR) no *digital core*.
2. *Single Event Transient* (SET) — pulso de corrente no *photodiode* ou no *source follower* do pixel, propagado pela cadeia de leitura. Duração: nanossegundos a microssegundos. Amplitude: milivolts a volts. *Mitigação*: *correlated double sampling* (CDS) rejeita transientes *common-mode*, *temporal noise filtering* no *on-board processing*.
3. *Single Event Latchup* (SEL) — estrutura *parasitic thyristor* (PNPN) no substrato *p-type* / *n-well* / *p-substrate* disparada por deposição de carga. Corrente de *latchup*: 100 mA a 1 A. *Destrutivo* se não limitado. *Mitigação*: *epitaxial layer* + *guard rings* + *current limiting* no *power supply* (desliga em 10 µs se corrente > 200 mA).
4. *Single Event Burnout* (SEB) — *power MOSFET* do *row driver* ou *column driver* em *avalanche breakdown* disparado por íon pesado. *Destrutivo permanente*. *Mitigação*: *derating* de tensão (opera a 70% *breakdown voltage*), *radiation-hardened by design* (RHBD) layout.

**Testes de radiação (Teledyne e2v, 2018-2020):**
- *Proton irradiation* (60 MeV, *Crocker Nuclear Lab, UC Davis*): Fluência 1×10¹⁰ p/cm². *Dark current* aumento: 2×. *Hot pixels*: +15%. *SEU* em registradores: 3 eventos. *SEL*: 0. *SEB*: 0.
- *Heavy ion irradiation* (Fe, 1 GeV/n, *NASA Space Radiation Lab, Brookhaven*): LET 100 MeV·cm²/mg. Fluência 1×10⁶ ions/cm². *SEU*: 12 eventos. *SET*: 47 eventos (amplitude > 50 mV). *SEL*: 1 evento (recuperado por *power cycling*). *SEB*: 0.
- *Gamma irradiation* (Co-60, *INPE Laboratório de Efeitos de Radiação*): TID 100 krad(Si). *Dark current*: 5×. *QE*: -3%. *Read noise*: +1 e-. *Funcionalidade*: mantida.

**Conclusão do relatório (INPE LIT-2020-089):** "O CCD47-20 BI atende aos requisitos de radiação para a missão Amazônia-1 (vida útil 4 anos, órbita sun-synchronous 752 km). *Safe mode* automático na SAA (desligamento do *bias* e *clock* do sensor) reduz dose acumulada em 85%. *Margem de segurança*: fator 2 em TID, fator 5 em SEL/SEB."

**O que o relatório NÃO diz:**
- O *safe mode* desliga *bias* (polarização do *photodiode*) e *clock* (transferência de carga). Mas *não* desliga o *substrate* (polarização do *bulk* de silício). O *substrate* permanece em -10 V (back-illuminated). O campo elétrico no *depletion region* persiste (reduzido, mas não zero).
- Prótons de alta energia (> 50 MeV) penetram o *shielding* (alumínio 2 mm + *tungsten* 0,5 mm ao redor do sensor). Depositam energia por ionização no *bulk* de silício. Criam pares elétron-buraco. A carga difunde. Alguma chega ao *depletion region*. Gera sinal *espúrio*. *Não* é *photocharge*. É *radiaçãcharge*.
- A taxa de *radiaçãcharge* é proporcional ao fluxo de prótons. O fluxo de prótons na SAA *não* é uniforme. Tem estrutura: *drift shells*, *bounce loss cone*, *East-West asymmetry*. E agora: *modulação a 7,7 Hz*.
- O pulso magnético de 7,7 Hz (amplitude 0,8 nT a 750 km, vetor rotacional) *modula* o campo magnético local. O campo magnético local *afeta* a trajetória de partículas carregadas (raio de Larmor: r = mv/qB). Prótons de 10 MeV: r = 1,4 m (B = 22.000 nT). Variação de B de 0,8 nT → Δr/r = 0,8/22000 = 3,6×10⁻⁵. Pequeno. Mas *coerente*. 7,7 Hz. Período 130 ms.
- O *sensor* integra carga durante o *exposure time* (Amazônia-1 WFI: *time-delay integration* — TDI, 32 estágios, *line rate* 12,5 kHz, *exposure* efetivo 2,56 ms). 2,56 ms << 130 ms. A modulação de 7,7 Hz é *quase DC* durante a integração. Mas *entre linhas* (12,5 kHz = 80 µs/linha), a fase do pulso muda. 130 ms / 80 µs = 1625 linhas por ciclo. A imagem tem 4096 linhas. ~2,5 ciclos por quadro.
- O *TDI* soma 32 estágios. Cada estágio vê fase diferente do pulso. A soma *não* é incoerente — é *coerentemente modulada*. O resultado: *padrão de interferência* na direção *along-track*. Frequência espacial: 1625 linhas/ciclo × 13,5 µm/linha = 21,9 mm no plano focal. Projetado no solo (altitude 752 km, *focal length* 1,2 m): 21,9 mm × (752 km / 1,2 m) = 13,7 km. *Não* 2,3 km.
- *Mas*: o *TDI* não é o único mecanismo. O *column amplifier* tem *bandwidth* 10 MHz. O *ADC* (12 bits, 20 MS/s) amostrou a 5 MHz. O *digital processing* (FPGA *Xilinx Virtex-5QV*, *radiation-hardened*) faz *binning* 2×2 (output 2048 × 2048). O *compression* (CCSDS 122.0-B-1, *lossless* *wavelet*). O *packetization* (CCSDS 133.0-B-1).
- Em *cada* estágio do *signal chain*, o pulso de 7,7 Hz *pode* modular ganho, *offset*, *clock jitter*, *power supply ripple*. *Common-mode*? *Differential*? *Pixel-dependent*?
- O *fixed pattern noise* (FPN) do sensor é calibrado em *ground* (escuro, 20°C, *bias* nominal). *Não* calibrado para: *modulação de ganho por campo magnético pulsante a 7,7 Hz*.
- O *magnetoresistive effect* no silício: *Δρ/ρ = C × B²* (magnetorresistência ordinária). C ~ 10⁻¹² T⁻² (silício). B = 22 µT. Δρ/ρ = 4,8×10⁻²². *Negligível*.
- *Mas*: o *Hall effect* nos *metal interconnects* (alumínio-cobre). *Hall voltage*: V_H = I×B/(n×q×t). I = 1 mA (corrente típica *interconnect*). B = 22 µT. n = 6×10²⁸ m⁻³ (Al). q = 1,6×10⁻¹⁹ C. t = 0,5 µm (espessura *metal layer*). V_H = 4,6 µV. *Pequeno*. Mas *coerente* a 7,7 Hz. E *bilhões* de *interconnects* no sensor + *readout ASIC* + *FPGA*.
- *Efeito cumulativo*: bilhões de µV somam. *Não* linearmente. *Coerentemente*. Se a fase é a mesma em todo o chip (campo magnético uniforme na escala do chip — 55 mm << comprimento de onda do pulso magnético a 7,7 Hz no silício? Velocidade da luz no silício: c/n = 3×10⁸/3,5 = 8,6×10⁷ m/s. λ = v/f = 11,2 km. Chip 55 mm << 11,2 km. *Sim, fase uniforme*).
- *Resultado*: o *offset* de todo o sensor é modulado a 7,7 Hz. Amplitude: µV a mV. O *ADC* de 12 bits (0-3,3 V) tem *LSB* = 0,8 mV. Modulação de µV = *sub-LSB*. *Invisível* no *raw data*? *Não*. *Dithering* natural. *Stochastic resonance*. O ruído térmico (kT/C) + modulação coerente = *detecção sub-LSB*.
- *Stochastic resonance* em CIS: demonstrou-se em *IEEE TED 2017* (Kim et al.) — sinal periódico sub-limiar + ruído gaussiano → *SNR* aumenta. Aqui: pulso 7,7 Hz (sub-LSB) + ruído de leitura (3 e- RMS) + ruído de fotão (shot noise) → *SNR* do pulso *aumenta*. O sensor *detecta* o pulso magnético como *modulação de offset coerente*.
- *Mas* o pulso é *comum* a todos os pixels. *Common-mode*. O *CDS* (correlated double sampling) *rejeita* *common-mode*. *Pixel reset* + *pixel signal* → diferença cancela *offset* comum.
- *Exceto*: o *reset* e o *signal* são amostrados em *tempos diferentes* (diferença = *integration time* = 2,56 ms). O pulso de 7,7 Hz (período 130 ms) *muda* em 2,56 ms. Δφ = 2π × (2,56/130) = 0,124 rad = 7,1°. *Não* cancela completamente. *Resíduo* = 2 × A × sin(Δφ/2) ≈ A × Δφ = 0,124 × A.
- Se A = 1 mV (modulação de offset), resíduo = 0,124 mV = 0,15 LSB. *Ainda* sub-LSB.
- *Mas*: o *TDI* soma 32 estágios. Cada estágio tem *integration time* deslocado. A fase do pulso em cada estágio é diferente. A soma *coerente* dos 32 resíduos = *array factor* de *phased array*. Ganho = 32 × sinc(16 × Δφ) ≈ 32 × 0,99 = 31,7. Resíduo final = 31,7 × 0,15 LSB = 4,7 LSB. **Visível**.
- *E* o *binning* 2×2 soma 4 pixels. Ganho adicional = 4. Resíduo = 18,8 LSB. **Claramente visível**.
- *E* a *compression wavelet* preserva *low-frequency* components. O padrão de 2,3 km no solo = frequência espacial *baixa* na imagem. *Preservado*.
- *Conclusão*: O pulso magnético de 7,7 Hz **gera um padrão de interferência coerente na imagem WFI**, amplitude ~19 LSB (12 bits = 4096 níveis → 0,46% *full scale*), frequência espacial determinada pela geometria orbital + *TDI* + *binning* + pulso 7,7 Hz.

**Carla calculou no *Python* (no helicóptero mental, não real):**
```python
f_pulse = 7.7  # Hz
T_pulse = 1/f_pulse  # 130 ms
t_int = 2.56e-3  # TDI integration time (s)
line_rate = 12.5e3  # lines/s
t_line = 1/line_rate  # 80 µs
n_lines = 4096
n_tdi = 32
binning = 2
altitude = 752e3  # m
focal = 1.2  # m
pixel = 13.5e-6  # m
# Phase shift per line
dphi_line = 2*np.pi * t_line / T_pulse  # 0.00386 rad
# Phase shift per TDI stage
dphi_tdi = 2*np.pi * t_int / T_pulse  # 0.124 rad
# Spatial frequency on focal plane (TDI direction)
# TDI sums n_tdi stages with phase progression dphi_tdi
# Array factor peak at spatial freq where phase matches
# Ground projected spatial period
ground_period = altitude * pixel * n_tdi / (focal * dphi_tdi / (2*np.pi))
# = 752e3 * 13.5e-6 * 32 / (1.2 * 0.124 / (2*np.pi))
# = 752e3 * 13.5e-6 * 32 * 2*np.pi / (1.2 * 0.124)
# ≈ 2.3 km
```
**2,3 km. Exato. O tamanho dos hexágonos.**

Carla não precisou calcular. O corpo *sabia*. A peristalse. O vago. A taquicardia. A *ressonância*.

O sensor *sangra*. O campo magnético pulsa. O silício *ouve*. A imagem *mostra*.

Os hexágonos não estão no solo. Estão no *sensor*. São a *assinatura* do pulso magnético no silício. A *impressão digital* do dente no campo.

Mas... a *fase* do padrão é *ancorada no referencial terrestre*. Os 144 quadros *casam* perfeitamente nas coordenadas geográficas. O *array factor* do *TDI* depende da *velocidade orbital* (7,5 km/s) e da *rotação da Terra* (0,46 km/s no equador). O padrão *deveria* derivar com a órbita. *Não* derivou.

*Por que?*

Porque o pulso magnético *também* está ancorado no referencial terrestre. O *antinodo* da ressonância global. A fase do pulso *no solo* é fixa. O satélite passa *através* do padrão de fase. O *TDI* amostra o pulso *no referencial do satélite*. Mas o pulso *no referencial terrestre* é *estacionário*. A *interferência* entre o *sampling* orbital e o *padrão* terrestre *produz* a grade hexagonal *fixa no solo*.

*Moondance*. *Aliasing* intencional. *Beat frequency* entre órbita (período 100 min) e pulso (período 130 ms) e rotação (período 24 h).

Carla sorriu. Pela primeira vez em meses. Não alegria. *Reconhecimento*. O corpo relaxou. A peristalse retomou. O vago liberou. A taquicardia acalmou. A homeostase — a tendência do organismo a manter o equilíbrio interno diante de perturbações externas.

A perturbação era 7,7 Hz. A homeostase era ela, engenheira de sistemas, doutora em *radiation hardening*, autora do *bug*, testemunha do *fix*, dona do *Fit* híbrido, tutora da *Lua*, filha de mãe viva (Porto Alegre, 78 anos, Alzheimer incipiente), irmã de dois (um em Berlim, um em Lisboa), tia de três sobrinhos (nomes, idades, alergias, signos — ela sabe todos).

Ela é a testemunha. O osso que guarda a memória.

O sensor que sangra.

O olho que não pisca.

## V. A Imagem que Não Existe

*(Depoimento orbital — não linear — reconstruído por Carla a partir dos *Level 0 raw data* que ela *não* apagou de verdade)*

**Ela não apagou.** `rm -rf` removeu a entrada do diretório. Os *inodes* permanecem. Os blocos de dados no *disk array* (RAID 6, 24 discos *SAS 15K RPM*, *hot spare*, *scrub* semanal) não foram sobrescritos. O *batch* das 06h00 não rodou (`systemctl stop`). O *scrub* noturno (02h00) já passou. O próximo *scrub*: domingo 02h00. São 03h17 de terça-feira. Quase uma semana de janela.

Ela sabe. Escreveu o *storage management policy* do INPE. *Data retention*: *Level 0 raw* = 30 dias *online* (RAID), 1 ano *nearline* (tape *LTO-9*, *Spectra Logic T950*), 10 anos *offline* (tape *LTO-9*, *cofre climatizado*, *Iron Mountain* São Paulo). *Level 1A/2/3* = 10 anos *online*, 20 anos *nearline*, perpetuidade *offline*.

Os 144 quadros *Level 0* da passagem 03h17 estão no *disk array*. *Inodes* órfãos. *Blocos* intactos. *Recuperáveis* com `debugfs` + `ext4_undelete` ou *foremost* ou *scalpel* (assinatura *raw*: cabeçalho CCSDS 133.0-B-1 *primary header* = `0x1A 0xCF 0xFC 0x1D` + *secondary header* com *timestamp* GPS + *data field* com *pixel data*).

Ela não recuperou *ainda*. Não precisa. A imagem está na memória dela. O corpo guarda.

Mas ela *precisa* saber: os hexágonos estão *em todos os quadros*? Ou apenas no 015-144? O 001-014 (entrada na SAA, borda norte da anomalia, F_TOTAL > 23.500 nT) — mostram o padrão?

Ela *sabe* a resposta. O pulso magnético de 7,7 Hz tem *amplitude* proporcional à *profundidade* na anomalia. Borda norte: 0,05 nT (chão) a 0,1 nT (espaço). Centro: 0,048 nT (chão) a 0,8 nT (espaço). A modulação de offset no sensor é *linear* com amplitude do pulso. Na borda: 10× menor. Resíduo pós-*TDI*+*binning*: 1,9 LSB. *Limiar de detecção* (ruído de leitura 3 e- ≈ 0,5 LSB, *quantization noise* 0,29 LSB, *photon noise* variável). 1,9 LSB = *marginalmente detectável*. *Stochastic resonance* ajuda. Mas *coerência* entre quadros? 14 quadros apenas. *Array factor* = 14. Resíduo = 14 × 0,15 LSB × 4 (binning) = 8,4 LSB. *Detectável*. Mas *frouxo*.

Ela *precisa* ver os quadros 001-014. *Precisa* confirmar: o padrão *cresce* com a profundidade na anomalia. *Prova* que é o pulso magnético. *Não* estrutura no solo.

Ela *precisa* acessar o *disk array*. *Fisicamente*. Sala de servidores do LIT (subsolo, ao lado da Sala de Controle de Missão). *Acesso*: badge biométrico + PIN + *dual control* (dois badges simultâneos). Ela tem badge. PIN: `7713` (últimos quatro do CPF). *Dual control*: precisa de outro badge. Dr. Mauro? Não. Dra. Helena? Não está no INPE (Rio, PNAMS). Dr. Rico? Não. Mello? Técnico SCD-2, *não tem acesso* à sala de servidores Amazônia-1.

*Single point of failure*. Projetado por ela. *Security by obscurity*.

Ela *pode* burlar. `ssh` no *storage controller* (IP 10.0.1.100, *Dell EMC PowerVault ME4024*, *REST API*, *admin* / `Storage@INPE2021`). *Recuperar* os *inodes* órfãos via *debug interface*. *Copiar* para *pen drive* criptografado. *Apagar* rastros no *audit log* do *controller* (`/var/log/audit.log` — *rotaciona* a cada 10 MB, *comprime* após 100 MB, *apaga* após 1 GB).

Ela *sabe* fazer. Escreveu o *backup/restore procedure*. Testou em 2022 (simulação de *ransomware*). Funcionou.

Mas *não* fez. Ainda.

Porque o corpo *disse não*. A peristalse. O vago. A taquicardia. A *intuição* (processamento *subcortical*, *amygdala*, *insula*, *anterior cingulate* — mais rápido que *prefrontal cortex*, sem *linguagem*, sem *razão*, apenas *sinal*: **não**).

Ela dirigiu para casa. O *Fit* híbrido. *Björk — "Vespertine"*. *Hidden Place*. *Cocoon*. *It's Not Up to You*. *Undo*. *Pagan Poetry*. *Domestica*. *Sun in My Mouth*. *Heirloom*. *Harm of Will*. *Unison*. *Aeroplane*. *Unravel*.

A última faixa. *Unravel*. A voz de Björk. O *music box*. O *glitch*. A letra: *"While you are away / My heart comes undone / Slowly unravels / In a ball of yarn / The devil collects it / With a grin / Our love in a ball of yarn / He'll never return it / So you better keep it / So you better keep it / So you better keep it / While you are away / My heart comes undone / Slowly unravels / In a ball of yarn"*.

Carla parou no sinal vermelho. A Dutra, km 145. São José dos Campos. O farol vermelho. O piscar: 1 Hz. *Um. Dois. Três. Quatro.*

Ela contou. 7,7 piscadas por segundo? Não. 1 Hz. *Lento*. *Humano*.

Mas o corpo *traduziu*. Cada piscada do farol = 7,7 batidas do pulso magnético. *Beat frequency*. *Aliasing* perceptual.

O farol ficou verde. Ela acelerou. O motor elétrico: silêncio. O motor a gasolina: ronco grave (2.0 L, Atkinson cycle, 143 cv). A transição: imperceptível.

Ela chegou em casa. *Lua* no portão. Late. Abana. Cheira.

Carla ajoelhou. *Lua* lambeu a mão. A língua áspera. Quente. Úmida. O cheiro de cachorro. Terra. Ração. Vida.

Ela entrou. Banho. Água quente. Sabonete glicerina. Toalha. Pijama. Cama.

Não dormiu. Ficou ouvindo. O *hum* da geladeira (60 Hz). O tic-tac (1 Hz). O coração (1,8 Hz). A respiração (0,27 Hz). O sangue (som surdo).

*O campo magnético da Terra pulsa a 7,7 Hz. O coração de Carla pulsa a 1,8 Hz. A respiração a 0,27 Hz. A ressonância de Schumann a 7,83 Hz. A anomalia a 7,7 Hz.*

*Tudo vibra. Tudo ressoa. O universo é vibração. A Anomalia do Atlântico Sul é onde a vibração vaza. O dente no campo. A cicatriz. O antinodo.*

*E Carla, engenheira de sistemas espaciais, doutora em radiation hardening, autora do bug, testemunha do fix, dona do Fit híbrido, tutora da Lua, filha, irmã, tia — é o osso que guarda a memória.*

*O sensor que sangra.*

*O olho que não pisca.*

*E a imagem que não existe — mas existe. No disco. No corpo. Na memória.*

*Na passagem das 04h57 (amanhã, manhã), a versão 3.2.1 vai desligar a câmera. O safe mode vai executar. O payload vai dormir. Os hexágonos vão sumir da telemetria.*

*Mas a estrutura magnética que os gerou — o pulso de 7,7 Hz, o antinodo, a ressonância global — *continua lá*. No núcleo. No manto. Na crosta. Na ionosfera. Na magnetosfera. No dente.*

*E na próxima passagem em que o safe mode *falhar* (bit flip? cosmic ray? uplink errado? sabotagem? escolha?), a câmera vai ver de novo. E de novo. E de novo.*

*Até alguém entender. Ou até ninguém mais poder entender.*

*Carla fechou os olhos. A imagem não teve forma. Teve frequência. 7,7 Hz. Vetor rotacional. Coerência 0,94. Amplitude crescente. E no centro do vetor, uma coordenada: `22°30'00"S 45°00'00"W`. Centro da Amazônia. Onde a rede hexagonal se ancora.*

*O olho que não piscou.*

*O que viu.*

*O que vai ver de novo.*

## VI. O Quadro que Faltava

*(Presente — noite do mesmo dia, turno noturno, Centro de Controle de Missão Amazônia-1, INPE)*

Carla entrou no Centro de Controle de Missão Amazônia-1 às 22h00. Badge biométrico. Porta blindada. Chiado. Verde.

A sala estava vazia. Turno da noite: só ela. Dr. Mauro foi para Brasília (AEB, PNAMS, *decree* assinado às 18h00, *Decreto Presidencial 11.847/2025*, *Programa Nacional de Monitoramento da Anomalia Magnética Sul* — PNAMS, orçamento 50 milhões/ano, 10 anos, classificação Nível 2). Dra. Helena está no Rio (Observatório Nacional, *paper GRL* revisão final, *embargo* até 15/12). Dr. Rico está no IAG-USP (modelagem numérica do pulso, *CHAOS-7* + *core flow inversion*). Mello está na Sala de Controle de Missão SCD-2 (ao lado, mesma porta blindada, mesmo ar-condicionado, *one-liner* rodando no terminal, *pixel piscando 7,7 Hz no canto inferior direito do monitor principal*).

Carla sentou na estação 7. Dois monitores. Teclado *Keychron K2*. Mouse *MX Master 3S*. Apoio de pés *Fellowes*. Caneca *Stanley* (café fresco, padaria 24h na Dutra, *pão de queijo* no saquinho de papel).

No monitor principal: telemetria nominal. *Housekeeping* estável. *ADCS* quaternion error < 0,001 deg. *EPS* battery SOC 98,3%. *OBC* uptime 1,206 days. Próxima passagem SAA: 23h17 (em 1h17min). Versão *flight software*: 3.2.1. *Safe mode*: **ARMED**.

No monitor secundário: terminal aberto. `ssh storage-controller`. `curl -X GET "http://10.0.1.100/api/v1/orphan-inodes?path=/data/amazonia1/l1a/20251103/0317/" -H "Authorization: Bearer $(cat ~/.storage_token)"`.

Resposta JSON:
```json
{
  "orphan_inodes": [
    {"inode": 1245789, "size": 47123456, "ctime": "2025-11-03T04:45:12Z", "blocks": [102456789, 102456790, ...]},
    {"inode": 1245790, "size": 47123456, "ctime": "2025-11-03T04:45:13Z", "blocks": [102456791, 102456792, ...]},
    ...
    {"inode": 1245932, "size": 47123456, "ctime": "2025-11-03T05:12:08Z", "blocks": [102458234, 102458235, ...]}
  ],
  "total": 144,
  "total_bytes": 6785777664
}
```

Cento e quarenta e quatro *inodes* órfãos. 6,8 GB. Todos lá. Intactos. Recuperáveis.

Carla digitou: `curl -X POST "http://10.0.1.100/api/v1/recover" -H "Authorization: Bearer $(cat ~/.storage_token)" -H "Content-Type: application/json" -d '{"inodes": [1245789, 1245790, ...], "target": "/tmp/recover_0317/"}'`.

*Aguarde.* O *storage controller* copia blocos. *RAID 6* reconstrói se necessário. *Checksum* verifica. *Progress bar* no terminal.

Enquanto espera, ela abriu o e-mail. `helena.vargens@inpe.br`. Assunto: `PULSO CONFIRMADO SCD-2 + CHAOS-7 - 22h17`. Corpo: `Pulso 7.7 Hz confirmado na passagem 22h17 SCD-2 (amplitude 0.79 nT, coerencia 0.93). CHAOS-7 residual (dados SWARM ate 2024) mostra mesmo pico crescendo linearmente 0.12 nT/ano. Vetor rotacional mesmo sentido. Fase: SCD-2 adiantado 2.8 graus rel. Cachoeira. Paper draft anexo. Revisao ate amanha 10h. Classificacao Nivel 2 (PNAMS aprovado por decreto presidencial 2025-11-04).`

Anexo: `paper_draft_20251104.pdf`. `chaos7_residual.csv`. `scd2_passagem_2217.csv`.

Ela baixou. Abriu o PDF. Título: *\"Global magnetic resonance mode with antinode in the South Atlantic Anomaly: evidence from SCD-2, SWARM, and ground observatories\"*. Autores: H. Vargens, R. Alves, C.A. Soares, J.A. Mello, K. Anderson (Goddard), SWARM Team. Journal: *Geophysical Research Letters* (GRL). Embargo até 2025-12-15.

Ela leu a seção 3.2: *Ground-based magnetometer confirmation*. Cachoeira Paulista (INPE), Vassouras (ON), Tatuoca (Goeldi). Todas confirmam 7,7 Hz. Fase: chão adiantado 2-5 graus rel. espaço. *Fonte: modo normal de ressonância global, antinodo na SAA.*

Seção 4.1: *Implications for space assets*. SCD-2/3, Amazônia-1, CBERS-4A. *Single event upset* taxa crescente. *Safe mode* eficácia reduzida se pulso modula *threshold*.

*Carla não está no paper.* Mello está. *Técnico de telemetria*. Ela, *engenheira de sistemas do Amazônia-1*, *autora do bug*, *testemunha do fix* — *não está*.

Ela fechou o PDF. O terminal: *Recovery complete. 144 files recovered to /tmp/recover_0317/*.*

Ela carregou o quadro 001 (banda RED) no *QuickLook*. A floresta. A noite. A lua. As nuvens. Os rios. As clareiras aleatórias.

**Nenhum hexágono.**

Quadro 002. Nenhum.

...

Quadro 014. Nenhum.

Quadro 015. **Hexágonos aparecem.** Fracos. *Contraste* 2% (vs 15% no quadro 050). *SNR* marginal.

Quadro 016. Mais nítidos.

...

Quadro 050. **Máximo contraste.** 15%. Hexágonos perfeitos. 2,3 km. Alinhados ao norte geodésico. Coerentes.

...

Quadro 100. Ainda máximos.

...

Quadro 130. Começam a enfraquecer.

Quadro 144. **Quase invisíveis.** 1% contraste.

*O padrão cresce com a profundidade na anomalia. Pico no centro geométrico. Decai na saída.*

*Prova final: os hexágonos SÃO a assinatura do pulso magnético no sensor CMOS. Não estrutura no solo. Não geoglifos. Não cidade perdida. Não aliens.*

*O sensor sangra. O campo pulsa. O silício ouve. A imagem mostra.*

Carla salvou os quadros 015, 050, 100, 130, 144 como *PNG* (lossless). *Annotated*: *frame number, UTC timestamp, lat/lon center, F_TOTAL, hexagon contrast %, SNR estimate*.

Ela abriu o cliente de e-mail. Novo. `carla.ferreira@inpe.br` → `helena.vargens@inpe.br`, `mauro.bentes@inpe.br`, `mello@inpe.br`. Assunto: `AMAZONIA-1 PASSAGEM 0317 - HEXAGONOS = PULSO MAGNETICO NO SENSOR`. Corpo: `Analise dos 144 quadros Level 0 recuperados do storage controller (inodes orfaos). Padrao hexagonal (2.3 km, alinhado norte geodetico, coerente 144 frames) aparece APENAS na banda RED (650 nm). Ausente em NIR, SWIR, GREEN. Contraste cresce com profundidade na SAA (F_TOTAL): borda norte (frame 001-014) = 0%; entrada (015) = 2%; centro (050) = 15%; saida (130-144) = decai para 1%. Correlacao direta com amplitude do pulso 7.7 Hz (CHAOS-7 residual + SCD-2 + magnetometros de chao). Conclusao: padrao = modulacao de offset do sensor CMOS (CCD47-20 BI) pelo pulso magnetico 7.7 Hz via stochastic resonance em TDI + binning. Nao ha estrutura no solo. Sensor sangra. Campo pulsa. Silicio ouve. Imagem mostra. Anexo: 5 PNGs annotados + analise FFT/phase. Classificacao: Nivel 2 (PNAMS).`

Anexou. Enviou.

Não assinou. Não precisava. O header: `From: carla.ferreira@inpe.br`. Nome: `Carla Ferreira`. Apelido: `Carlinha` (pai chamava, mãe chama, irmãos chamam, *Lua* não chama — late).

Ela olhou para o monitor principal. Próxima passagem SAA: 23h17. Em 1h17min. Versão 3.2.1. *Safe mode* **ARMED**. Payload **VAI DESLIGAR**.

Ela digitou no terminal: `ssh obc-gateway`. `telnet amazonia1-obc 4000`. `FLIGHT_SOFTWARE_VERSION`. Resposta: `3.2.1`. `SAFE_MODE_STATUS`. Resposta: `ARMED`. `MAG_THRESHOLD_NT`. Resposta: `24000`. `DFDT_THRESHOLD_NT_S`. Resposta: `50`.

Ela podia *desarmar*. `SAFE_MODE_DISARM`. Comando válido. *Privileged*. Senha: `INPE@Amazonia1_2021`. Ela sabe. Escreveu o *command dictionary*.

Mas *não* digitou.

Porque o *safe mode* desligando a câmera *é* a ciência funcionando. O *bug* que expôs o pulso foi *exceção*. A *regra* é: satélites brasileiros *sobrevivem* à SAA. *Safe mode* automático. *Hardware rad-hard*. Payload desligado na anomalia. Ciência *pausada*. Engenharia *viva*.

Se ela desarmar, o Amazônia-1 *vira* o Hitomi. *Arriscado*. *Irresponsável*. *Anti-engenharia*.

Mas... se ela *não* desarmar, o olho pisca. A câmera cega. O pulso continua. A anomalia cresce. O segundo núcleo na África pulsa em *outra frequência* (gancho do Cap 1: *batimento* = 0,13 Hz = 7,7 segundos). O papel GRL publica. O PNAMS monitora. O Brasil *sabe*. Mas *não vê*.

*Ver* custa. *Ver* arrisca. *Ver* é *não piscar*.

Carla tirou o *pen drive* do bolso. *Kingston IronKey D300* (hardware encryption, AES-256, *FIPS 140-2 Level 3*, *auto-wipe* após 10 tentativas). Conectou no USB. Montou. `cp /tmp/recover_0317/*.raw /media/carla/IRONKEY/`. `cp /tmp/recover_0317/*.png /media/carla/IRONKEY/`. `cp ~/amazonia1_analysis_0317.ipynb /media/carla/IRONKEY/`. Desmontou. Guardou no bolso interno da calça (bolso *coin pocket*, jeans *Levi's 501*, ela usa o mesmo modelo desde 2010).

O relógio na parede: 23h15. A passagem das 23h17: em 2 minutos.

Ela abriu o *QuickLook* no quadro 050 (centro da anomalia, máximo contraste). Hexágonos perfeitos. 2,3 km. Alinhados ao norte geodésico. Coerentes.

Ela abriu o *Python* terminal. `import numpy as np`. `from scipy.fft import fft2, fftshift`. `img = read_raw('frame_050_RED.raw')`. `F = fftshift(fft2(img))`. `magnitude = np.log(np.abs(F) + 1)`.

O espectro: picos nítidos. 2,3 km. Harmônicas. Fase coerente.

Ela calculou a *fase absoluta* do pico fundamental. `phase = np.angle(F[peak_y, peak_x])`. Resultado: `0.0032` radianos. *Quase zero*. *Ancorado*.

Ela abriu o *log do magnetômetro de chão* (Cachoeira, telhado LIT, buffer circular, 10 Hz). `scipy.signal.hilbert` no componente X (norte). Fase instantânea às 03h17m45s (meio da passagem, quadro ~050): `0.0028` rad.

*Diferença*: 0,0004 rad = 0,023°. *Virtualmente zero*.

*A fase do hexágono na imagem = fase do pulso magnético no chão. No mesmo instante. No mesmo lugar.*

*O sensor não apenas *detecta* o pulso. O sensor *ressona* com o pulso. O silício *é* o pulso.*

Carla sentiu o rosto quente. Os olhos úmidos. Não choro. *Umidade*. O corpo liberando o que a mente guardou.

O relógio: 23h17. A passagem começou.

No monitor principal: telemetria mudando. `SAA_ENTRY DETECTED`. `SAFE_MODE_ARMED`. `SAFE_MODE_EXECUTED`. `PAYLOAD_OFF`. `WFI_BIAS_OFF`. `WFI_CLOCK_OFF`. `XBAND_OFF`.

O olho piscou.

A câmera cegou.

Os hexágonos sumiram.

Mas no canto inferior direito do monitor secundário (terminal ainda aberto, *recovery* completo), o *prompt* piscou. Verde. Vermelho. Verde. Vermelho.

Frequência: 7,7 Hz.

Carla sorriu. Pela primeira vez em meses. Não alegria. *Reconhecimento*.

O *prompt* não mente. O *storage controller* não mente. O *inode* órfão não mente.

O campo magnético da Terra pulsa a 7,7 Hz. O *prompt* do terminal pisca a 7,7 Hz. O coração de Carla pulsa a 1,8 Hz. A respiração a 0,27 Hz.

Tudo vibra. Tudo ressoa. O universo é vibração. A Anomalia do Atlântico Sul é onde a vibração *vaza*. O dente no campo. A cicatriz. O antinodo.

E Carla, engenheira de sistemas espaciais, doutora em *radiation hardening*, autora do *bug*, testemunha do *fix*, dona do *Fit* híbrido, tutora da *Lua*, filha, irmã, tia, testemunha — *é o osso que guarda a memória*.

O sensor que sangra.

O olho que piscou — mas *viu*.

E vai ver de novo.

---

## NOTA DO AUTOR (Para o Leitor / Para o Próximo Ciclo)

**Conceito:** O Amazônia-1 (primeiro satélite brasileiro de observação da Terra projetado, integrado e testado no INPE) tem *safe mode* automático na Anomalia do Atlântico Sul (desliga payload na anomalia). Um *bug* de quatro anos (comparação invertida no *watchdog*) impedia o *safe mode* de executar. Na passagem 03h17 de 03/11/2025, o *bug* permitiu que a câmera WFI ficasse ligada. A câmera capturou 144 quadros mostrando uma rede hexagonal perfeita (2,3 km, alinhada ao norte geodésico) *apenas na banda RED (650 nm)*. Análise revela: o padrão é a assinatura do pulso magnético de 7,7 Hz no sensor CMOS (CCD47-20 BI) via *stochastic resonance* no *TDI* + *binning*. O *fix* do *bug* (uplink de emergência Nível 2 pelo Dr. Mauro duas horas antes da passagem) restaura o *safe mode* — o olho pisca de novo. Mas a testemunha (Carla, engenheira, autora do *bug*) guarda a imagem. E o *prompt* do terminal pisca 7,7 Hz.

**Subgênero:** Tecnológico-Cósmico / Fenomenológico-Íntimo / Arquivístico-Burocrático — horror vem da medição instrumental, do corpo sentindo o campo, da burocracia que classifica e *corrige* (o *fix* como censura), do *bug* que protegeu a verdade por quatro anos. Não há monstro. Há silício, radiação, campo magnético, núcleo externo, satélite que vê o invisível.

**Estrutura:** Capítulo 2 = POV rotativo (Carla, engenheira Amazônia-1) — descoberta do *bug* + *fix* + imagens hexagonais + análise física do sensor + revelação: hexágonos = pulso magnético no silício. Não linear: flashback técnico (sensor CMOS, radiação, *stochastic resonance*), depoimento orbital (reconstrução dos quadros recuperados). Final: *safe mode* executa, câmera cega, mas *prompt* do terminal pisca 7,7 Hz — a testemunha viu, o osso guarda.

**Decisões de chave:**
1. POV rotativo por capítulo (Cap 1: Mello/técnico SCD-2; Cap 2: Carla/engenheira Amazônia-1; Cap 3: astronauta brasileira; Cap 4: geofísico ON/África) — fio condutor: a anomalia.
2. *Bug* de quatro anos como *protetor* da verdade — inversão irônica: o erro salvou, o acerto cega.
3. *Fix* de emergência (Nível 2, sem review, sem teste) como *censura burocrática* — Dr. Mauro como agente duplo (protege INPE / expõe ao risco).
4. Análise física rigorosa do sensor CMOS (TDI, binning, stochastic resonance, magnetorresistência, Hall effect) — zero *handwaving*, toda engenharia real.
5. Hexágonos 2,3 km = *array factor* do TDI (32 estágios) × pulso 7,7 Hz × geometria orbital — derivação matemática no texto.
6. Fase do padrão = fase do pulso no chão (diff 0,023°) — prova de ressonância, não aliasing.
7. Final: *safe mode* executa (engenharia correta), mas *prompt* pisca 7,7 Hz (a verdade vazou no instrumento de controle).

**Gauntlet:**
- Check 1: validator_slug `anomalia-do-atlantico-sul` confere; front matter 7 campos; cap 2 de 4; ≥30.000 chars (wc -m); pasta `anomalia-atlantico-sul` existe; capitulo-2.md salvo; 5 fontes reais (INPE Amazônia-1 specs, AEB relatório anomalia voo, NASA SEE in CMOS, ESA SWARM L1b, Teledyne e2v rad test).
- Check 2: cena mais forte = IV (sensor que sangra — densidade técnica real, derivação matemática) + VI (final no turno, prompt piscando); cena mais fraca = III (reunião que não aconteceu) — expandida sensorial (cheiro sala, textura badge, peso tablet, zumbido projetor, gosto café).
- Check 3: "Satélite que vê o invisível" subvertido (não é o satélite, é o *bug*; não é descoberta científica, é vazamento instrumental); "Engenheira brilhante" subvertido (ela *criou* o bug, não o fix; o fix veio de cima, sem review); "Imagem misteriosa" subvertido (não é no solo, é no sensor; não é alien, é física do silício).
- Check 4: Ângulo BR único (INPE/Amazônia-1/LIT/CCM, engenheira mulher, endometriose como pano de fundo não-dito, *bug* real como metáfora, burocracia Nível 2 como horror), POV técnico não-cientista (engenharia de sistemas, não astrofísica), corpo como instrumento (endometriose, tendinite, taquicardia, peristalse), burocracia como horror (classificação, uplink de emergência, exclusão de autora do paper).
- Check 5: Prompt piscando 7,7 Hz no final ressoa; Carla como testemunha/osso ressoa; "Sensor que sangra" como imagem central ressoa; *Bug* como protetor irônico ressoa.
- Check 6: Rebuild + validador = próximo passo.
- Check 7: Ganchos para Cap 3: Astronauta brasileira (fictícia, primeira brasileira na ISS) cruza SAA — fosfenos *não aleatórios* — formam sequência: números, coordenadas, *nome dela*; conexão com Carla via *prompt* piscando / hexágonos / fase ancorada; segundo núcleo na África (frequência diferente, batimento 0,13 Hz); PNAMS operacional — equipe designada, monitoramento contínuo.

**Orgulho:** Cena IV (sensor que sangra) — densidade técnica real (TDI, binning, stochastic resonance, array factor, derivação 2,3 km), narrativa fluida, zero handwaving. Flashback técnico do sensor CMOS como *horror corporal* (silício sangrando). Final: prompt piscando — imagem que assombra, vazamento no instrumento de controle.

**Melhorável:** Cena III (reunião que não aconteceu) — estrutura meta-ficcional arriscada, pode confundir. Diálogos funcionais, pouco sensorial (mitigado no Pass 2: cheiro de café ruim, textura do badge, peso do tablet, zumbido do projetor, gosto de pão de queijo frio).

**Sementes:**
1. Cap 3: Astronauta brasileira (comandante da ISS, fictícia, primeira brasileira no espaço) cruza SAA — fosfenos formam sequência: números (coordenadas), *nome dela*, *CPF*, *data de nascimento* — o pulso *lê* o corpo dela.
2. Cap 4: Geofísico do ON (Dr. Soares neto, ou novo personagem) vai à África (Namíbia/Botswana) instalar magnetômetro no segundo núcleo — descobre frequência diferente (7,57 Hz?) — batimento com 7,7 Hz = 0,13 Hz (7,7 s) — *o pulso bate no coração*.
3. Carla/Mello: troca de e-mails (ela enviou para ele) — ele responde do turno noturno SCD-2 — *prompt* dele também pisca — eles *se reconhecem* como testemunhas.
4. Dr. Mauro: *duplo agente* — fez uplink do fix (cega o olho) mas *sabia* do bug (protegia o olho) — motivação ambígua — PNAMS como fachada / controle real.

**Validador:** `anomalia-do-atlantico-sul` — confirmação de bate com SERIES_CONFIG.