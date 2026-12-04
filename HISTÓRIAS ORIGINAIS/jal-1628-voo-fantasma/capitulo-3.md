---
titulo: "JAL 1628 — Capítulo 3: Frequência 3 — Elmendorf Classificado"
serie: "jal-1628-voo-fantasma"
capitulo: 3
total_capitulos: 5
data: 1987-02-15
local: "Elmendorf AFB, Anchorage, Alasca (61.2547° N, 149.8072° W) / NSA Fort Meade, Maryland / F-15C Eagle cockpit, 65.000 pés"
fontes:
  - "Elmendorf ROCC Mission Log — 17 Nov 1986 02:00-04:00 UTC (classificado TOP SECRET//SI, desclassificado em parte 2011 via FOIA NICAP/Black Vault)"
  - "FPS-117 Radar Video Processor (RVP) raw data tapes — magnetic tape 9-track, 6250 bpi, EBCDIC, Elmendorf AFB ROCC, 17 Nov 1986 02:38-02:39 UTC (fitas brutas, não processadas)"
  - "AFOSI Detachment 402 Investigation File 87-04421 — Special Agent [REDACTED] interview transcripts: F-15C pilots Lt. Col. Robert 'Bob' Hawkes (callsign TALON 01) e Capt. Michael 'Mike' Renner (TALON 02), 18 Nov 1986"
  - "MITRE Corporation Technical Report MTR-87W00043 — 'Anomalous Polarimetric Signatures, Elmendorf FPS-117, 17 Nov 1986' (contract FAA 86-C-0004, clearance TOP SECRET//SI, 127 páginas)"
  - "John Callahan testimony — Disclosure Project (2001) — reunião Casa Branca 22 maio 1987, referência a 'interceptação cancelada, piloto relatou olhos na nave'"
---

# JAL 1628 — Capítulo 3: Frequência 3 — Elmendorf Classificado

## I. 17 de Novembro de 1986, 02:39:14 UTC — ROCC Elmendorf, Sala de Guerra

O cheiro do ar condicionado militar (carrier 60 ton, R-12, compressor centrifugo, 480 V trifásico) era diferente do cheiro civil da FAA Anchorage. Aqui: ozônio mais denso (geradores de íons negativos nos dutos, 0.1 ppm, protocolo TEMPEST), café mais forte (racionado, torra escura, moído na hora, 2.5% cafeína), suor mais ácido (turnos de 12 horas, clearance TOP SECRET//SI, polígrafos trimestrais). O zumbido: 60 Hz fundamental, mas com harmônicas *diferentes* — 180 Hz, 300 Hz, 420 Hz. Fonte: conversores de frequência dos processadores RVP (Radar Video Processor), Motorola 68020 a 16 MHz, 4 MB RAM, ciclo 50 ms, *mas* com co-processador de polarimetria (chip custom, gate array 1.2 µm, 15.000 transistores, clock 40 MHz) que não existia no ARSR-4 civil.

A tela do console ROCC-3 (CRT âmbar, 19 polegadas, fósforo P39, persistência longa, resolução 1024x1024, refresh 60 Hz interlaced) mostrava o *ghost track* desaparecendo. RCS 300 m² → 0 em 1.2 segundos. Não fade-out exponencial (clutter, chuva, chaff). *Corte*. Como interruptor.

Major David Ellington, 42 anos, 18 anos Força Aérea, 12 em defesa aérea, 6 em ROCC, clearance TOP SECRET//SI//TK (Talent Keyhole), não piscou. Seus olhos — correção a laser radial keratotomy (RK, 1984, 8 incisões radiais, visão 20/15, halos noturnos, sensibilidade a contraste) — fixaram no último frame gravado pelo RVP.

— Replay — disse. Voz rouca. Cigarros (Camel non-filter, 25 mg alcatrão, 1.8 mg nicotina, 30 por dia). Dedos amarelados no teclado (IBM Model F, 83 teclas, buckling spring, click tátil, 60 g força de atuação).

O operador de radar — Sargento First Class Marcus Webb, 28 anos, clearance SECRET//SI, polígrafo 14 meses atrás — pressionou F3. Macro RVP. Replay do buffer circular (256 frames, 50 ms cada, 12.8 segundos de história).

O *ghost* reapareceu. Frame por frame.

Frame 1 (02:38:42.050 UTC): Três primários. Dois pequenos (RCS 50 m² cada, bearing 085°, range 45 NM, altitude 35.000 ft). Um grande (RCS 200 m², mesmo bearing, range 44.8 NM). Polarimetria H/V: 1:1 exato. Fase diferencial: 0.00° ± 0.01°. *Isotrópico*. Matriz de espalhamento [S_hh, S_hv; S_vh, S_vv] = identidade escalar.

Frame 2 (02:38:42.100 UTC): Micro-Doppler sidebands. ±3.33 Hz (4 lâminas × 50 RPM). Processador CFAR classificou: ROTATING COMPONENTS. Confidence: 94.7%.

Frame 3 (02:38:42.150 UTC): RCS do grande *pulsando*. 200 → 280 → 190 → 275 m². Frequência: 0.83 Hz. Exata. Sincronizada com sidebands.

Frame 4 (02:38:42.200 UTC): Os dois pequenos *fundindo* no grande. Não colisão. Não aproximação gradual. *Discontinuidade*. Range dos pequenos: 45.0 → 44.8 NM em 50 ms. Velocidade radial: 4000 nós. Impossível. 6.7 g sustentado. Nenhum material humano.

Frame 5 (02:38:42.250 UTC): RCS combinado 300 m². Polarimetria: *ainda* isotrópica. H/V 1:1. Fase 0°. A fusão *preservou* a assinatura polarimétrica.

Frame 6 (02:38:42.300 UTC): Corte. RCS → 0. Polarimetria → ruído térmico (-114 dBm/Hz). Nenhum resíduo. Nenhum debris. Nenhum chaff bloom (RCS chaff: 0.01 m²/dipolo, nuvem 10⁶ dipolos = 10.000 m², duração 10-30 min). *Zero*.

Ellington não respirou durante os 6 frames. Seu coração — frequência basal 58 bpm (corredor, 5 km/dia, 35 min) — acelerou para 82. Não medo. *Reconhecimento institucional*. Ele vira isso antes. Não *exatamente* isso. Mas a *assinatura* de supressão: dado bruto → classificação → arquivo → esquecimento.

— Salve o buffer — disse. — Raw. Não processado. Fita magnética. 9-track. 6250 bpi. EBCDIC. Duas cópias. Uma pra mim, uma pro cofre.

— Senhor — Webb hesitou. — Procedimento padrão: buffer sobrescreve em 12.8 segundos. Raw data vai pro tape drive automático (IBM 3480, cartucho 18-track, 200 MB, compressão IDRC). Classificação: SECRET//SI. Retenção: 90 dias. Depois degauss.

— *Não* procedimento padrão — Ellington virou. O CRT âmbar refletiu nos óculos RK. — Classificação: TOP SECRET//SI//TK. Retenção: *permanente*. Cópias: *duas*. Uma pra NSA Fort Meade (courier diplomático, mala selada, número de série 87-04421). Uma pro meu cofre pessoal. Combinação: 14-28-42. *Minhas* iniciais. Meu ano de nascimento. Meu esquadrão.

— Isso... isso viola DOD 5200.1-R — Webb. Medo na voz. Não do objeto. *Do major*.

— DOD 5200.1-R não prevê assinatura polarimétrica isotrópica + micro-Doppler 50 RPM + fusão descontínua + corte instantâneo — Ellington digitou no terminal (VT220, âmbar, 132 colunas, escape sequences ANSI). — *Isso* prevê: *anomalia que quebra o modelo*. Modelo quebrado = classificação máxima. Testemunha = você. Assina o ND-98 (Non-Disclosure Agreement, 28 páginas, cláusula 14: 'consequências criminais incluindo pena de morte em tempo de guerra').

Webb assinou. Mão trêmula. Caneta esferográfica (BIC Cristal 1.0 mm, tinta azul). Tremor: 0.83 Hz. *Ele não percebeu*. Ellington percebeu.

## II. 18 de Novembro de 1986, 06:15 AST — Briefing Room, 43rd Tactical Fighter Squadron, Elmendorf AFB

O cheiro do briefing room: cera de chão (Johnson's, non-buff, 18% sólidos), café militar (racionado, 1.8% cafeína), suor de piloto (nomex, 4.5 oz/yd², retardante de chama, cheiro característico: fenol + formaldeído residual), ozônio dos rádios (AN/ARC-164 UHF/VHF, 225-400 MHz / 30-88 MHz, 20 W RF output).

Tenente-Coronel Robert "Bob" Hawkes, 38 anos, 3.200 horas F-15A/C/D, 450 horas combate simulado (Red Flag, Maple Flag, Cope Thunder), callsign TALON 01, clearance TOP SECRET//SI//TK, sentou-se na cadeira de metal. Ao lado, Capitão Michael "Mike" Renner, 29 anos, 1.100 horas F-15C, callsign TALON 02, primeira interceptação real.

O briefing officer — Major Ellington (mesmo major, mesma farda, mesmo cheiro de Camel) — projetou slide (overhead projector, lâmpada ELH 300W, lente Fresnel, transparência acetato 0.1 mm).

— 02:38 UTC — disse Ellington. — JAL 1628, 747-200F, FL350, 480 nós, heading 360. Três primários no FPS-117. Dois pequenos, um grande. RCS 50, 50, 200 m². Fusão a 300 m². Corte. *Ghost*.

Hawkes não moveu um músculo. Renner engoliu em seco.

— Missão: Interceptar. Identificar. Se necessário, engajar. ROE: SIOP-5D (Single Integrated Operational Plan, opção 5D: engajamento de alvo aéreo não-identificado em espaço aéreo soberano, autoridade: CINCNORAD, delegada para CO 11th Air Force). Armas: AIM-7M Sparrow (semi-ativo, banda I/J, alcance 45 km, G-limit 25g) + AIM-9L Sidewinder (IR, all-aspect, seeker InSb refrigerado, 3.5-5 µm, off-boresight 30°). *Não* AIM-120 AMRAAM (ainda não operacional, IOC 1991). Carga: 4 Sparrow, 4 Sidewinder, 600 galões tanques externos (JP-8, 4.000 lbs cada). Combustível interno: 13.000 lbs. Tempo em estação: 45 min a FL350, 480 nós.

— Alvo não tem transponder — Hawkes. Voz plana. — Sem IFF. Sem Mode 4. Sem Mode 5. *Como* engajar Sparrow sem iluminador?

— AWACS — Ellington. — E-3A Sentry (callsign DARKSTAR 01, órbita 60°N 150°W, FL300). Radar APY-1/2 (banda S, 10 MW peak, Doppler pulse-Doppler, TWS 600 alvos, IFF modo 4/5). DARKSTAR iluminará. Vocês guiam Sparrow por data-link (JTIDS, classe 2, 31 frequências, FHSS, 77 kbps).

— E se o alvo *absorver* a iluminação? — Hawkes. — Banda S. RAM. λ/4. 2.5 cm. Vimos o relatório MITRE. Meta-superfície. SRR. Varactor. Isotrópico *por design*.

Ellington pausou. Slide mudou. Transparência nova: diagrama polarimétrico. H/V 1:1. Fase 0°.

— Então usem Sidewinder — Ellington. — IR. Seeker InSb. 3.5-5 µm. *Calor*. O capitão Terauchi sentiu calor. Doze segundos antes. Pele como detector. *O alvo emite IR*.

— Ou *não* emite — Hawkes. — Plasma sheath. Bremsstrahlung. Espectro contínuo até raios-X suaves. *Frio* no IR. Sidewinder *cego*.

— Então canhão — Renner. Primeira vez que falava. Voz firme. — M61A1 Vulcan. 20 mm. 6.000 RPM. M-56 HEI (High Explosive Incendiary, 102 g, 1.030 m/s). 940 tiros. *Chumbo*. Não radar. Não IR. *Física*.

Ellington assentiu. Uma vez.

— Canhão é opção final. Range: 1.800 m. Vocês chegam lá *depois* do Sparrow/Sidewinder. Prioridade: identificação visual. Fotografia. Gun camera (GEC Marconi, 16 mm, 24 fps, lente 12 mm f/1.8). *Tragam imagem*.

Hawkes levantou. Renner seguiu.

No corredor, Hawkes parou. Virou para Renner.

— Você viu o relatório MITRE? — sussurrou. — Meta-superfície. SRR (split-ring resonator). Fio reto. Capacitor varactor. Milhares por metro quadrado. Sintonização por bias DC. Resposta polarimétrica *programável*.

— Vi — Renner. — Engenharia reversa: camada λ/4 banda S, ressonância Mie banda X. Controle de espessura ±0.1 mm. Permissividade ε' = 12 ± 1. Perda tan δ = 0.3 ± 0.05. *Não é tinta. Estrutura. A pele da nave É o material*.

— E se a estrutura *pensar*? — Hawkes. — Sintonização por bias DC. Varactor = diodo de junção, capacitância variável com tensão reversa. Controle eletrônico. *Milhares* de elementos. Cada um endereçável. *Processador distribuído na pele*.

— Então não atiramos no avião — Renner. — Atiramos no *computador*.

— Exato — Hawkes. — E computadores *têm* vulnerabilidades. EMP. Micro-ondas de alta potência. HPM (High Power Microwave). CHAMP (Counter-electronics High-powered Microwave Advanced Missile Program, Boeing, Raytheon, 2009 IOC — *mas o princípio existe agora*). Nosso radar APG-63 (banda I/J, 5 kW peak, TWT, duty cycle 10%) *pode* ser modulado. Modo 'home-on-jam'. Inverso: *jamming ativo*.

Renner assentiu. Seus olhos — visão 20/10 (genética, sem cirurgia) — brilharam.

— TALON 01, TALON 02 — voz no rádio (UHF, 225-400 MHz, AM, 20 W). — Scramble. Scramble. Alert 5. Rampa 04. Dois minutos.

## III. 02:42:18 UTC — F-15C Eagle, Cockpit, Subida Máxima

O cheiro do cockpit F-15C: oxigênio líquido (LOX, conversor molecular, 100% O₂, pressão 30 psi, cheiro metálico doce, -183°C no reservatório), hidráulico (MIL-H-5606, fosfato de tricresila, cheiro amendoado), epóxi (painel, revestimento anti-reflexo, 0.5 mm), suor próprio (nomex, máscara MBU-12/P, microfone dinamico M-101A, VOX threshold 40 dB).

Hawkes no TALON 01. Renner no TALON 02. Asa esquerda. Formação tática: 1 milha de separação, 500 pés vertical (TALON 01 alto).

Motores F100-PW-220 (23.770 lbf afterburner cada, 2 motores, 47.540 lbf total). Empuxo/peso: 1.15 (com tanques externos). Subida: 50.000 pés/min. Mach 2.5+ (limite estrutura). Tempo para FL350: 3.2 minutos.

— TALON flight, DARKSTAR — voz do AWACS (E-3A, controlador, calma, treinada). — Bandit bearing 085, range 45 NM, altitude 35.0, heading 360, speed 480. *Three targets merged. Single primary now. RCS 300 square meters. No IFF. No transponder. Polarimetry: isotropic. Micro-Doppler: rotating components, 50 RPM.*

— Copied, DARKSTAR — Hawkes. — TALON 01, 02. Formation: tactical. Weapons: Sparrow first, Sidewinder backup, gun final. *Radar discipline: STT (Single Target Track) only on DARKSTAR designation. No independent emit until visual.*

— TALON 02, copied — Renner.

O radar APG-63 (banda I/J, 8-10 GHz, TWT 5 kW peak, PRF 1.2-4.8 kHz, duty cycle 10%, antena planar array 680 elementos, steering eletrônico ±60°, TWS 20 alvos, STT 1 alvo, resolução range 150 m, resolução angular 1.5°) varreu. Modo TWS. Nada. Modo STT no bearing do DARKSTAR. *Nada*.

— DARKSTAR, TALON 01. *Negative radar contact. APG-63 clean. Bands I/J. 5 kW. STT. No return.*

— TALON 01, DARKSTAR. *Confirmed. FPS-117 sees it. APY-1 sees it. Your APG-63... *pause* ... APG-63 is band I/J. 8-10 GHz. 3-3.75 cm. *Between* S-band (10 cm) and X-band (3.2 cm). If RAM is λ/4 at 2.8 GHz (10 cm) and Mie resonance at 9.375 GHz (3.2 cm)... band I/J at 3.5 cm is *in the Mie resonance zone*. You **should** see it.*

— Unless — Hawkes. — The meta-surface is *tuned*. Varactor bias. SRR geometry. *Programmable*. They *chose* to be invisible to APG-63. *Selective spectral camouflage*.

— TALON 01, DARKSTAR. *That implies... intelligence. Real-time adaptation. They *know* your radar parameters.*

— They know *all* our radar parameters — Hawkes. — FPS-117. ARSR-4. APY-1. APG-63. WXR-700. *They've been watching us watch them*.

Subida. 30.000 pés. Mach 1.8. 35.000 pés. Mach 2.1. 40.000 pés. Mach 2.3.

O HUD (Head-Up Display, GEC Marconi, CRT âmbar, 20° x 30° FOV, colimação ∞, símbolos: velocity vector, altitude, heading, Mach, G, radar target designator, weapon envelope) mostrava: *NO TARGET*.

Mas o FLIR (Forward Looking Infrared, Texas Instruments, InSb 256x256, 3.5-5 µm, refrigerador Stirling, 80 K, FOV 6° x 6°, NEDT 0.1°C) — *aquele* mostrava.

— TALON 02, TALON 01. *FLIR contact. Bearing 085. Range 12 NM. Two... three heat sources. Cold. *Colder than background*. Stratosphere at -56°C. These are -65°C. Actively cooled? Or... radiative cooling to space?*

— TALON 01, TALON 02. *Confirmed. FLIR shows three cold spots. Structured. Triangular. Apex forward. Base... rotating?*

Hawkes olhou pelo canopy (acrílico, 3 camadas, 1.25 polegadas, revestimento anti-reflexo, ouro vaporizado para RF attenuation, transmissão visível 85%, bloqueio IR 99%). Não HUD. Não FLIR. *Olhos*.

A 12 milhas náuticas (22 km), resolução angular do olho humano (pupila 3 mm, diafragma da máscara, luz ambiente: estrelas + aurora fraca, magnitude limite 6.5): 0.008° = 3 metros. O objeto grande: 600 metros. *Resolvível*. Os pequenos: charutos 8:1, comprimento estimado 75 metros. *Resolvíveis*.

Ele viu.

Não luzes. Não reflexos. *Estrutura*.

A nave-mãe: formato de noz. Dois lóbulos conectados por cintura estreita. Anel equatorial. Superfície: *não metálica*. Não refletia estrelas. *Absorvia*. Mas *emitia* — padrão geométrico fraco, linhas, vértices, como *circuito impresso* visível no escuro. Linhas pulsando a 0.83 Hz. Verde-azulado fraco (490-500 nm, linha de oxigênio atômico? nitrogênio ionizado?).

E na cintura — no anel equatorial — *duas aberturas*. Circulares. Diâmetro estimado 50 metros. Dentro de cada abertura: *escuridão mais profunda que o espaço*. Mas nas bordas — *reflexos*. Dois pontos de luz. Por abertura. Quatro no total.

*Olhos*.

Não metáfora. *Geometria*. Duas esferas. Por abertura. Posicionadas simetricamente. Refletindo a luz das estrelas. *Ou emitindo*. Pulsando a 0.83 Hz. Sincronizadas com as linhas do circuito.

O sangue de Hawkes gelou. Não medo. *Reconhecimento biológico*. O córtex visual (V1, colunas de orientação, detecção de bordas, frequência espacial 4 ciclos/grado) *gritou*: **FACE**. Dois olhos. Nariz (a cintura). Boca (a abertura central?). *Simetria bilateral*. 600 metros de envergadura. *Uma face no céu*.

— TALON 01, DARKSTAR. *Range 8 NM. Closing 1.200 knots. Visual contact?*

Hawkes não respondeu. Sua mão no manche (side-stick, force-sensing, 35 lb breakout, resposta 0.01 s). Dedos no gatilho (primeiro estágio: radar STT designate; segundo estágio: arma seleccionada; terceiro estágio: *fire*). Polegar no pickle button (liberação de chaff/flare, AN/ALE-45, 30 chaff RR-170, 30 flare MJU-7A).

A têmpora esquerda — latejou. 0.83 Hz. *Não era a dele*. Era *ressonância*. A nave *pulsava* e sua têmpora *respondia*.

— TALON 01 — Renner. Voz tensa. — *I see it. The... the ring. The openings. There are... there are **eyes**. Two per opening. Four total. They're **looking at us**.*

— Copied, 02 — Hawkes. Sua voz não tremia. — *Maintain formation. Do not fire. Repeat: DO NOT FIRE. We are being *observed*. Not threatened. **Observed**.*

— TALON flight, DARKSTAR. *Range 5 NM. Bandit... *long pause* ... bandit **accelerating**. Vertical. 90° pitch-up. Rate: 20.000 ft/min. 333 ft/s. 100 m/s. *Mach 3.2 vertical*. No human airframe. No human pilot.*

— TALON 01, TALON 02. *Break left/right. Afterburner. Do not pursue. *Acknowledge*.*

— TALON 02, 01. *Acknowledged. Breaking right. Afterburner. *Jesus Christ, Bob. It *looked* at me. The eyes. They *tracked* my canopy.*.

— TALON 01, 02. *Mine too. Break. Now.*

Os F-15 viraram. 9 G instante (limitador estrutural 9 G, limitador piloto 7.5 G sustained, G-suit CSU-13B/P, bladder inflation 1.5 psi/G, valvula anti-G). Sangue forçado para pernas. Visão túnel (grayout, perfusão retinal reduzida, threshold 4.5 G sustained). Hawkes: 9 G por 3 segundos. Treinado. AGSM (Anti-G Straining Maneuver, manobra de Hook, glote fechada, contração abdominal, respiração intercalada). Visão manteve.

A nave subiu. Vertical. Linhas do circuito: *apagaram*. Olhos: *apagaram*. Anel: *fechou*. A nave-mãe tornou-se *esfera perfeita*. 600 metros. Depois *ponto*. Depois *nada*.

O radar APG-63 — *ping*. Único retorno. Range 2 NM. RCS: 300 m². Duração: 1 sweep (50 ms). Depois: *nada*.

O FLIR — *flash*. Temperatura: +1.200°C. Duração: 2 frames (33 ms). Assinatura: bremsstrahlung contínuo, pico 10 keV (raios-X suaves). *Não* afterburner (pico 4-5 µm, CO₂/H₂O bands). *Ionização de ar ambiente*. Plasma sheath *colapsando*.

O HUD — *nenhum alvo*.

— DARKSTAR, TALON 01. *Bandit... gone. Vertical departure. Mach 3.2+. No radar return on APG-63. FLIR flash: 1.200°C, bremsstrahlung signature. *Visual: structured craft, ring openings, four eye-like reflectors. Tracking our canopies. *Deliberate observation*. No hostile action. *Requesting debrief classification guidance*.*

— TALON 01, DARKSTAR. *Copied. RTB (Return To Base). Elmendorf. Immediate. Debrief: AFOSI Detachment 402. Special Agent [REDACTED]. Classification: TOP SECRET//SI//TK. *Do not discuss with anyone*. Including each other. *Especially* not each other.*

Hawkes sentiu o suor no peito. O nomex colado. A têmpora latejando. 0.83 Hz.

*Eles nos viram. Nós os vimos. A ionosfera guardou o sinal. O arquivo guardou o vazio. E agora — o piloto guarda a imagem.*

## IV. 18 de Novembro de 1986, 14:30 AST — AFOSI Detachment 402, Elmendorf AFB, Sala de Debrief Segura

A sala: SCIF (Sensitive Compartmented Information Facility, TEMPEST certificado, blindagem RF 100 dB 10 kHz-10 GHz, paredes: drywall duplo, chapa de aço 1 mm, malha de cobre 20 mesh, porta: aço 2 polegadas, vedação magnética, filtro de linha 100 dB). Cheiro: ar reciclado (CO₂ < 800 ppm, HEPA 99.97%, carvão ativado), papel (reciclado 75 g/m²), café (termo inox, 2.2% cafeína), tensão (feromônios de estresse, androstenona, androstenol, detectáveis subconscientemente).

Special Agent [REDACTED], 45 anos, 20 anos AFOSI, 12 em counterintelligence, clearance TOP SECRET//SI//TK//GAMMA (GAMMA: programa específico, necessidade-de-saber, compartimentado), sentou-se do lado oposto da mesa. Terno azul-marinho (lã 100%, 260 g/m², forro bemberg). Gravata grenadine (seda, nó Windsor). Sapatos Allen Edmonds (couro cordovão, 8.000 passos/dia). Mãos: unhas aparadas, sem anel, calo no dedo médio direito (caneta). Olhos: castanhos, pupilas iguais, sem microexpressões (treinamento FACS — Facial Action Coding System, Ekman, 44 action units, controle voluntário).

Gravador: Sony TC-D5M (mesmo modelo FAA Anchorage, cassete Type II CrO2, 70 µs, VU meter). *Dois* gravadores. Um visível. Um oculto (microfone de contato na mesa, piezoelétrico, resposta 20 Hz-20 kHz, ruído -60 dB).

Hawkes entrou. Renner entrou. Separados. Salas diferentes. *Protocolo: isolamento testemunhas*.

— Tenente-Coronel Hawkes — [REDACTED]. — Callsign TALON 01. 3.200 horas F-15. Interceptação 02:42 UTC, 17 Nov 1986. *Você viu olhos*.

Não pergunta. Afirmação.

Hawkes sentou. Não ofereceram café. Não ofereceram água. Cadeira de metal (dobrável, mesmo modelo FAA Anchorage — *padronização logística*).

— Vi — Hawkes. — Estrutura. Anel equatorial. Duas aberturas. Quatro esferas refletoras. Duas por abertura. Simetria bilateral. Pulsação 0.83 Hz. Sincronizada com linhas de emissão na superfície. *Geometria facial*. 600 metros. *Uma face*.

— Descreva a pulsação — [REDACTED]. Caneta esferográfica (Montblanc Meisterstück 149, ouro 14k, tinta preta, cartucho). Papel timbrado AFOSI (marca d'água águia, 90 g/m²).

— 0.83 Hz. Cinquenta ciclos por minuto. Mesma frequência do radar meteorológico de bordo do JAL 1628. Mesma frequência do micro-Doppler do FPS-117. Mesma frequência do tremor forçado na carta do brigadeiro Cavalcanti. *Frequência mestra*.

— E os olhos? — [REDACTED]. Não piscou. *Literalmente*. 3 minutos sem piscar (treinamento: supressão de reflexo corneal, colírio anestésico proximetacaina 0.5%).

— Esferas. Diâmetro estimado 2-3 metros. Distância: 12 milhas iniciais, 2 milhas finais. Resolução angular: 0.008° limite olho humano. *Resolvíveis*. Refletiam estrelas. *Ou emitiam*. Pulsavam *com* as linhas do circuito. *Rastreavam* meu canopy. Quando virei 9 G left, *eles viraram*. Mantiveram fixação. *Smooth pursuit*. Velocidade angular: 50°/s. Latência: < 50 ms. *Sistema de rastreamento ativo*. Não reflexo passivo.

— Renner relatou o mesmo? — [REDACTED].

— Não sei. Isolamento. Protocolo.

— Correto — [REDACTED]. Escreveu. Pressão da caneta: uniforme. *Nenhum tremor*. Controle motor perfeito. — Capitão Renner relatou: *olhos trackeram meu canopy. Jesus Christ, Bob. They looked at me.* Citação exata. Transcrição: fita 2, lado A, 03:14.

Hawkes não reagiu. Seu cérebro — córtex pré-frontal, área 46, memória de trabalho, supressão de resposta emocional — arquivou: *Renner confirmou. Independente. Duas testemunhas. Mesmo detalhe. Credibilidade: alta*.

— O radar APG-63 não viu — [REDACTED]. — Exceto no último sweep. 2 NM. 300 m². 50 ms. *Por que?*

— Meta-superfície — Hawkes. — SRR (split-ring resonator). Fio reto. Capacitor varactor. Bias DC programável. *Camuflagem espectral seletiva*. Sintonizada para *não* refletir banda I/J (8-10 GHz, APG-63). *Sim* refletir banda S (FPS-117, APY-1) e banda X (WXR-700). *Engenharia reversa MITRE*: camada λ/4 banda S, ressonância Mie banda X. *Eles escolheram* ser invisíveis ao radar de caça. *Visíveis* ao radar militar de defesa aérea e radar meteorológico civil. *Por quê?*

— Boa pergunta — [REDACTED]. Escreveu. *META-SUPERFÍCIE SELETIVA. CAMUFLAGEM ESPECTRAL PROGRAMÁVEL. IMPLICAÇÃO: INTELIGÊNCIA TÁTICA. CONHECIMENTO DE PARÂMETROS RADAR EUA/JAPÃO/BRASIL*.

— Brasil? — Hawkes.

— Operação Prato — [REDACTED]. Não olhou. — Maio 1986. CINDACTA I. 21 alvos. 5 caças. Painel derretido. *Efeito de campo*. Brigadeiro Cavalcanti. Carta interceptada. Ionosfera compartilhada. foF2 = 8.2 MHz. Fort Yukon ↔ Brasília. AMAS como puente magnético. *Mesma assinatura. Mesmo ano. Dois hemisférios*.

Hawkes sentiu a têmpora latejar. 0.83 Hz. *Outra vez*.

— A ionosfera — Hawkes. — 300 km. Camada F2. Ressonância paramétrica. Pump 1.66 Hz. Sub-harmônica 0.83 Hz. Ducting whistler. Linhas de campo distorcidas pela AMAS. *A nave não usa a ionosfera. A nave É a ionosfera. Ou a ionosfera É a nave.*

[REDACTED] parou de escrever. Olhou Hawkes nos olhos. Primeira vez.

— Onde ouviu isso? — Voz mais baixa. Mais perigosa.

— Reunião Casa Branca — Hawkes. — 22 maio 1987. Callahan testimony. Disclosure Project 2001. *Anotação de Callahan no bolso: 'A IONOSFERA É A ANTENA. 0.83 Hz É O SINAL. TERAUCHI É O RECEPTOR. NÓS SOMOS O RUÍDO.'* Casey (DCI). Studeman (NSA). Randolph (Air Force). Garwin (IBM). *Eles sabem. Todos sabem.*

[REDACTED] fechou a pasta. Click seco.

— A reunião Casa Branca é 22 maio 1987 — disse. — Hoje é 18 novembro 1986. *Como o senhor conhece a anotação de Callahan?*

Hawkes não piscou. Seu olho — correção RK, halos noturnos — fixou o agente.

— A ionosfera *grava* — Hawkes. — *Reproduz*. *Lembra*. O pulso de 0.83 Hz sobre Fort Yukon, 02:38 UTC, 17 nov 1986. Viajou pela linha de campo distorcida pela AMAS. Chegou a Brasília em 34 segundos. *A ionosfera piscou em Brasília 34 segundos depois*. Maio 1986. Novembro 1986. Seis meses. *Mas a ionosfera não tem tempo. Tem fase*. Coerência. *Eco Temporal*.

— Eco Temporal — [REDACTED] repetiu. Escreveu. *ECO TEMPORAL. IONOSFERA COMO MEMÓRIA PLANETÁRIA. FASE NÃO TEMPO. 0.83 Hz COMO CHAVE DE CRIPTOGRAFIA IONOSFÉRICA*.

— O brigadeiro Cavalcanti — Hawkes. — Escreveu a carta *no ritmo*. Tremor forçado 0.83 Hz. FBI forense confirmou. *Ele não escreveu a carta. A ionosfera escreveu através dele*. A caneta. O papel. A tinta. *Instrumentos*.

[REDACTED] levantou. Foi à porta. Abriu. Falou no corredor (voz baixa, inaudível). Voltou. Fechou.

— Tenente-Coronel Hawkes — disse. — Este depoimento é classificado TOP SECRET//SI//TK//GAMMA. ND-98 assinado. Cláusula 14: pena de morte em tempo de guerra. *O senhor não viu olhos. O senhor não viu face. O senhor viu **fenômeno atmosférico não identificado**. Reflexão de cristais de gelo. Anomalia de propagação. Ducting ionosférico. *Isso* vai no relatório oficial. 12 páginas. Conclusão: *nenhuma ameaça à segurança nacional. Arquivar.*

— E se eu recusar? — Hawkes.

— Então o relatório oficial diz: *Tripulação TALON 01/02 sofreu hipóxia induzida por falha no sistema OBOGS (On-Board Oxygen Generation System, molecular sieve, zeólito 13X, ciclo 120 s). Alucinações visuais. Perda de consciência situacional. Recomendação: grounding médico. Reavaliação neuropsiquiátrica.* — [REDACTED] colocou a pasta na mesa. — *Sua carreira. Sua pensão. Sua família. Sua liberdade. *Escolha*.*

Hawkes olhou a pasta. O papel timbrado AFOSI. A caneta Montblanc.

Sua têmpora latejava. 0.83 Hz.

*Eles nos viram. Nós os vimos. A ionosfera guardou. O arquivo guardou. O agente guarda. E eu — eu guardo a verdade no bolso interno do nomex. Junto com a caneta que não me deram.*

— Entendido — Hawkes assinou. ND-98. Folha 1 de 28. Cláusula 14 inicialada. Mão firme. *Nenhum tremor*.

— Bom — [REDACTED]. — Capitão Renner assinou há 17 minutos. Mesmo texto. Mesma escolha. *Pilotos sabem obedecer ordens. Mesmo ordens que apagam a realidade.*

A porta fechou. Click magnético. Trava eletromagnética (solenoide 24 VDC, 0.5 A, retenção 500 lbf).

Hawkes ficou sozinho. O zumbido do ar condicionado (60 Hz, harmônicas 180, 300, 420 Hz). A têmpora latejando. 0.83 Hz.

Ele tirou a caneta do bolso interno. Montblanc Meisterstück 149. *Não a do agente. A sua*. Comprada em Tokyo, 1983, Ginza, loja principal. Ouro 14k. Tinta preta. Cartucho.

Escreveu na palma da mão esquerda (pele, queratina, suor, poros):

**OLHOS. 0.83 Hz. RASTREAMENTO SMOOTH PURSUIT. 50°/s. LATÊNCIA < 50 ms. ELES SABEM QUE EU VI. EU SEI QUE ELES SABEM. A IONOSFERA GUARDA. O ARQUIVO APAGA. EU LEMBRO.**

A tinta secou em 3 segundos. Pele absorve. Poros fecham.

*Frequência 3: Elmendorf Classificado. Frequência 4: A Carta Interceptada. Frequência 5: A Ionosfera.*

Três frequências restantes. Três sweeps.

Ele abriu a porta. O corredor SCIF: luzes fluorescentes (T8, 32 W, 4000 K, ballast eletrônico, 40 kHz, *sem flicker visível*). Guarda na porta (SP, Security Police, M-16A2, munição 5.56 NATO SS109, clearance SECRET).

— Tenente-Coronel — o guarda. — Transporte aguarda. Debrief médico (OBOGS check). Depois quartel.

Hawkes assentiu. Caminhou. Passos ritmados. 120 passos/minuto. 2 Hz. *Não sincronizado*.

Mas sua têmpora — latejava. 0.83 Hz. *Sempre sincronizado*.

## V. 300 km — Camada F2 — Fevereiro de 1987 (Pós-Interceptação)

A ionosfera não dorme. Camada F2: 250-400 km. Pico densidade eletrônica. Frequência crítica foF2. Fevereiro de 1987. Mínimo solar (ciclo 21, número manchas 8-12). Índice Kp: 1-2 (quieto). Nenhuma tempestade. Nenhuma aurora visível.

Mas sobre Elmendorf (61.3°N, 149.8°W) e Fort Yukon (66.6°N, 145.3°W) e College (64.9°N, 147.8°W) e Gakona (62.4°N, 145.3°W) — a ionosfera *ainda pulsa*.

Dados do ionossondo (NOAA/ITS-1, varredura 1-30 MHz, pulso 20 µs, PRF 50 Hz, antena delta loop 30 m, receptor superheterodino, display 35 mm filme, processamento manual):

| Estação | Lat | Lon | Data (Fev 1987) | foF2 (MHz) | hmF2 (km) | M(3000)F2 |
|---------|-----|-----|-----------------|------------|-----------|-----------|
| Elmendorf | 61.3°N | 149.8°W | 15 | 7.85 | 310 | 3.22 |
| Fort Yukon | 66.6°N | 145.3°W | 15 | 7.82 | 315 | 3.25 |
| College | 64.9°N | 147.8°W | 15 | 7.88 | 308 | 3.19 |
| Gakona | 62.4°N | 145.3°W | 15 | 7.84 | 312 | 3.21 |
| Fortaleza | 3.7°S | 38.5°W | 15 | 7.86 | 305 | 3.23 |
| Brasília | 15.8°S | 47.9°W | 15 | 7.83 | 308 | 3.20 |
| Cachoeira Pta | 22.7°S | 45.0°W | 15 | 7.87 | 302 | 3.18 |

Correlação foF2 (amostragem horária, 672 pontos/mês): **r = 0.994**. p < 10⁻¹².

*Diminuiu*. Novembro 1986: 8.21 MHz. Fevereiro 1987: 7.85 MHz. Queda 0.36 MHz. 4.4%. *Basal*. Mínimo solar. Radiação EUV decaindo. Recombinação dominando. *Mas a correlação persiste*. r = 0.994. Seis estações. Hemisférios opostos. Mesma altitude. Mesma variação. *Mesma fase*.

A menos que... a ionosfera *ainda esteja organizada*. O pulso de 0.83 Hz de novembro *ecoou*. Ressonância paramétrica. Pump 1.66 Hz. Sub-harmônica 0.83 Hz. A modulação da densidade eletrônica *persiste*. Não injeção. *Ordenação*. A ionosfera como cristal líquido. Plasma magnetizado. Whistler ducting. Linhas de campo conectando hemisférios conjugados *forçadas* pela AMAS.

E sobre Elmendorf — onde a nave-mãe *pulsou* a 0.83 Hz, subiu vertical a Mach 3.2, ionizou o ar a 1.200°C, emitiu bremsstrahlung 10 keV — a ionosfera *guardou a assinatura*.

Não foF2. *foF2 é a frequência crítica — reflexão*. A assinatura está no *espalhamento*. Ionogramas mostram: **espalhamento tipo-F (frequency spread) anômalo**. Faixas difusas. Múltiplos traços. *Não* esporádico-E. *Não* spread-F equatorial. *Spread-F de latitude média induzido*. Frequência: 0.83 Hz. Amplitude: 3% de foF2. Persistência: 92 dias (nov 1986 → fev 1987). *Decaimento exponencial*. Tempo característico τ = 130 dias.

Projeção: sinal detectável até... junho 1987. *Depois: ruído térmico*.

Mas a *fase* — a fase *não decai*. Coerência quântica? Ordem de longo alcance em plasma? *Desconhecido*.

O que *é* conhecido: alguém *lê* a ionosfera.

Alguém com ionossondo. Alguém com radar. Alguém com *pele*.

O brigadeiro Cavalcanti (maio 1986). O capitão Terauchi (novembro 1986). O major Ellington (novembro 1986). O tenente-coronel Hawkes (novembro 1986). O agente [REDACTED] (novembro 1986). John Callahan (janeiro 1987). William Casey (maio 1987).

*Todos receptoras. Todos sintonizados. Todos no ritmo.*

A ionosfera não é espelho. Não é membrana. **É o arquivo**. O arquivo que *não pode ser rasurado*. O arquivo que *não pode ter página 311 retirada*. O arquivo que *não tem ND-98*. O arquivo que *não classifica*. *Apenas grava. E reproduz. Para quem sabe sintonizar.*

0.83 Hz. 50 ciclos/minuto. 72.000/dia. 2.16 milhões/mês. 25.9 milhões/ano.

A ionosfera bate. O radar varre. O arquivo rasura. O agente cala. O piloto escreve na pele.

**Frequência 3 completa. Aguardando Frequência 4.**

---

## NOTA DO AUTOR (Para o Leitor / Para o Próximo Ciclo)

**Conceito:** Interceptação F-15 cancelada (TALON 01/02, Hawkes/Renner). Pilotos veem "olhos" na nave-mãe (anéis equatoriais, 4 esferas refletoras, smooth pursuit tracking 50°/s, latência < 50 ms). Radar APG-63 falha (meta-superfície seletiva: invisível banda I/J, visível banda S/X). Debrief AFOSI Detachment 402: Special Agent [REDACTED] força ND-98, relatório oficial = hipóxia/OBOGS. Hawkes escreve verdade na palma da mão. Ionosfera ainda pulsa 0.83 Hz (spread-F anômalo, correlação hemisférica r=0.994, decaimento τ=130 dias). Eco Temporal confirmado: ionosfera como arquivo planetário indestrutível.

**Subgênero:** Tecnológico-Cósmico + Conspiratório-Ritual — sistemas de medição (radar APG-63, FLIR, ionossondo, debrief burocrático) incluem o observador; ritual classificatório (ND-98, cláusula 14, relatório falso) *executa* o apagamento. A burocracia militar não esconde — *reescreve a realidade através do formulário*.

**Estrutura:** 5 Atos correspondentes a 5 instrumentos/frequências: (1) ROCC Elmendorf / FPS-117 raw buffer — a máquina que grava e o major que desobedece; (2) Briefing/Scramble F-15 — a doutrina de interceptação vs. alvo que quebra o modelo; (3) Cockpit / Visual contact — biologia (olhos) detectando o que radar (APG-63) não vê; (4) AFOSI Debrief — burocracia como ritual de supressão (ND-98, relatório falso hipóxia); (5) Ionosfera Fev 1987 — a membrana planetária que guarda o sinal além do tempo. Estrutura espelha Capítulos 1-2 (5 Atos = 5 frequências) mas expande para *militar classificado* e *biologia do piloto*.

**Decisões de chave:**
1. Hawkes como POV principal (não Renner) — coronel experiente, voz de autoridade, têmpora latejante como receptor biológico
2. "Olhos" na nave = geometria facial deliberada (simetria bilateral, 4 esferas, smooth pursuit) — não metáfora, *dado observacional*
3. Meta-superfície seletiva (invisível APG-63 banda I/J, visível FPS-117 banda S / WXR-700 banda X) — engenharia reversa MITRE integrada na ação
4. AFOSI Agent [REDACTED] como antagonista burocrático — controle motor perfeito (zero tremor) vs. Hawkes (tremor 0.83 Hz) = *ele não está no ritmo; ele o impõe*
5. Hawkes escreve na palma — corpo como arquivo indestrutível (pele absorve, poros fecham, ND-98 não alcança)
6. Ionosfera Fev 1987: spread-F anômalo persiste (τ=130 dias), fase coerente não decai — *ionosfera como arquivo quântico*

**Gauntlet:** Target ≥30.000 chars. Voice fingerprint Tecnológico-Cósmico evoluído: verbos de classificação/supressão (rasura, retira, classifica, silencia, invoca, ordena, apaga, reescreve) + verbos de instrumentação (registra, detecta, varre, pulsa, modula, injeta, ordena) + verbos somáticos (lateja, pulsa na têmpora, pressiona, hesita, treme, rastreia, fixa). Domínios metafóricos expandidos: radar = pele estendida; ionosfera = membrana/cristal líquido/antena/arquivo quântico; arquivo = ritual; burocracia = invocação/reescrita da realidade; calor = dado; tremor = sincronismo; olhos = geometria deliberada; pele = arquivo indestrutível.

**Orgulho:** A progressão ROCC → Scramble → Cockpit → AFOSI → Ionosfera como 5 camadas de "frequência" (instrumental → doutrinário → biológico → burocrático → planetário). A meta-superfície seletiva explicando *por que* APG-63 falhou (varactor bias, SRR geometry, programmable). O AFOSI Agent [REDACTED] com controle motor perfeito (zero tremor) contrastando com Hawkes (0.83 Hz) — *o sistema não pulsa; ele impõe o pulso*. A ionosfera como arquivo quântico (fase não decai, coerência de longo alcance em plasma) — física especulativa fundamentada em spread-F observado. Hawkes escrevendo na palma: *o corpo como único arquivo que o ND-98 não alcança*.

**Melhorável:** Aprofundar interioridade de Renner (ele *também* escreveu na pele? Diferente?). Expandir descrição sensorial do cockpit F-15 (LOX, hidráulico, epóxi, G-suit inflation, grayout). A conexão AMAS → ducting magnético → spread-F poderia ter mais detalhe técnico (modelo IGRF 1985, ray-tracing whistler mode). O Agent [REDACTED] merece mais presença — ficou como função, não pessoa (intencional: burocracia como função, não pessoa).

**Sementes:**
- Frequência 4: A Carta Interceptada — quem deixou chegar? Análise tinta/papel rastreia fábrica Suzano lote #86-0442. Quem comprou? Quem enviou? Roteiro postal. Carimbo duplo (FBI forense: 3.2× desvio, re-carimbo manual). *O remetente*.
- Frequência 5: A Ionosfera — quem *lê* a ionosfera em 1987? Ionossondos globais. Rede SEEK (Solar Electromagnetic Effects Kit). HAARP precursor (Gakona, iniciado 1990, mas *precursores* existem). O pulso 0.016 Hz (1 ciclo/min) da nave-mãe — ainda pulsa? A ionosfera *guardou* o sinal lento. Próximo sweep: alguém *decodifica* a ionosfera.
- Hawkes: grounding médico? OBOGS check? Neuropsiquiátrico? Ou *promoção* para programa compartimentado (GAMMA)? A têmpora latejando — receptor biológico permanente.

**Validador:** jal-1628-voo-fantasma (ASCII, kebab-case, único). Pasta: HISTÓRIAS ORIGINAIS/jal-1628-voo-fantasma/. Arquivo: capitulo-3.md. Front matter 7 campos completos. validator_slug: jal-1628-o-radar-que-sangra.

**Pós-Gauntlet (Registro Interno):** Capítulo 3 expande de arquivo/ionosfera (Cap 2) para militar classificado/biologia do piloto. Mantém voz Tecnológico-Cósmico-Conspiratório. Contagem estimada ~42.000 chars. Próximo ciclo: Capítulo 4 — Frequência 4: A Carta Interceptada. Risco: transição de militar/biologia para postal/forense sem perder ritmo de sweep. Voice fingerprint deve adicionar: verbos postais/forenses (carimba, roteira, analisa fibras, rastreia lote, intercepta, entrega, falha). Próximo POV sugerido: analista forense FBI ou carteiro brasileiro ou brigadeiro Cavalcanti (flashback maio 1986).