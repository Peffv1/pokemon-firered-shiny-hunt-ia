# RNG manipulation — shiny hunt de estáticos/gifts em Pokémon FireRed USA (BPRE, maker 01, rev. 0)

Contexto: save de exemplo com um shiny inicial já obtido.
Restrições respeitadas nesta pesquisa: **sem cheat, sem editor, sem escrita em RAM/save** —
só timing/inputs no emulador; o Pokémon é gerado pelo próprio jogo.
Leitura de memória aparece apenas como **observação** (calibração/verificação).
TID/SID foram lidos do save original somente leitura, usados internamente nos cálculos
e **não são expostos** neste relatório (nem o XOR deles). Originais não foram alterados.
ROM conferida pelo header (somente leitura): `POKEMON FIRE`, código `BPRE`, maker `01`, versão `0`.

Scripts próprios (sem código de terceiros baixado):
- `rng_calc.py` — calculadora LCRNG/Method 1 + leitura interna do save + estatísticas.
- `rng-calc-output.txt` — saída completa da execução com o save real.

## Resumo executivo (decisão)

1. **Rota recomendada no emulador (determinística, com observação):** não é preciso
   "caçar seed". Com o personagem parado em frente ao alvo (checkpoint), lê-se o estado
   atual `gRngValue` (observação), calcula-se quantos advances faltam até o próximo
   spread shiny Method 1, espera-se exatamente esse número de frames (inputs por frame)
   e aperta-se A na caixa de diálogo final. Espera média ≈ 8.192 advances ≈ 4.096 frames
   de overworld ≈ 69 s de tempo de jogo — em fast-forward, segundos. Acerto em 1 tentativa
   após calibrar o *delay* daquele encontro (1–2 tentativas de calibração).
2. **Rota cega estilo retail (sem ler memória durante a tentativa):** hard boot →
   apertar A/START na title screen num frame exato (isso fixa a seed de 16 bits via
   Timer1) → esperar na tela Continue (1 advance/frame) e no overworld (2 advances/frame)
   até o advance alvo → A final. Exige mapa frame→seed calibrado neste emulador/ROM/settings.
3. **Plano B (reset cego variando delay, 1/8192 por tentativa)** é ordens de magnitude
   pior: mediana 5.678 tentativas, média 8.192, 90% até 18.862 tentativas. Só faz sentido
   se observação de memória for proibida e a rota cega falhar.

---

## 1) Seed (Timer1/boot) e advances em FRLG

### O gerador
FRLG usa um LCRNG de 32 bits:

```
state_{n+1} = (0x41C64E6D * state_n + 0x6073) mod 2^32
Random()    = state >> 16        (após avançar o estado)
```

Cada chamada a `Random()` consome 1 *advance*. A seed inicial é um valor de 16 bits,
ou seja, um estado `0x0000XXXX`; todas as 65.536 seeds são pontos do mesmo ciclo de
2^32 estados. Trocar a seed = trocar o ponto de partida no ciclo, o que muda quantos
advances faltam até um spread desejado.

### De onde vem a seed
Na transição da title screen para a tela de Continue (aperto de A/START/L na title),
o jogo amostra o **Timer1** do GBA (`REG_TM1CNT_L`, timer de hardware ultrarrápido,
na prática contando ciclos de CPU) e usa esse valor de 16 bits como seed inicial
(`SeedRngAndSetTrainerId`). Consequências práticas:

- A seed depende do **tempo decorrido desde o boot** até o aperto na title, com
  resolução sub-frame: o jogo só lê inputs 1×/frame, então apertar no mesmo frame
  (a partir do mesmo boot) reproduz a mesma seed; apertar 1 frame depois dá outra seed
  (a lista de seeds "alcançáveis" é uma sequência ordenada pelo tempo de espera na title,
  ~1 seed nova por frame de espera, não qualquer valor de 16 bits a qualquer momento).
- **Inputs durante o boot/intro** (apertar, segurar, soltar botões), o **botão usado na
  title** (A, START ou L em modo L=A), **botões segurados durante a intro**
  (ex.: SELECT desde o boot, "blackout" L/R/A) e as **settings salvas** —
  **Sound** (Mono/Stereo) e **Button Mode** (Help/LR/L=A) — alteram o caminho de código/
  ciclos até a amostragem e deslocam o conjunto de seeds alcançáveis. Língua e versão
  (FireRed vs LeafGreen) também têm listas próprias.
- Por isso o procedimento retail padrão é: **não apertar nada durante a intro inteira**,
  um único aperto cronometrado na title screen, settings fixas e salvas antes.
  A intro completa leva >30 s; o aperto na title nunca é antes disso se nada for pulado.
- Text Speed e demais opções não mudam a seed, mas mudam quantos advances são
  consumidos depois (diálogos), ou seja, entram no *delay*/calibração — manter fixas.

### Hard boot vs soft reset
- **Retail:** soft reset (A+B+START+SELECT) **não** reinicia o contador de ciclos/Timer1,
  então as seeds após soft reset não são consistentes/reproduzíveis. Só o **hard boot**
  (desligar/ligar; tela do logo GAME BOY) zera a base e torna a seed função determinística
  do tempo até o aperto na title.
- **Emulador headless:** o equivalente ao hard boot é recriar/resetar o core
  (`core.reset()`/recarregar ROM) — determinístico: mesma sequência de inputs por frame
  ⇒ mesma seed, sempre. O combo de soft reset dentro do jogo também é determinístico se
  repetido no frame exato, mas a fase do Timer1 depende de todo o tempo de execução
  anterior, então o mapa de seeds muda; **não usar** para a rota cega. Usar hard reset do
  core a cada tentativa (ou restaurar um checkpoint anterior à title, que é equivalente
  em termos de estado — ver §3).

### Taxas de advance (depois da seed)
- **Tela Continue:** 1 advance/frame (~59,73 fps no GBA ⇒ ~60 advances/s).
- **Overworld:** **2 advances/frame** depois da primeira entrada num Pokémon Center;
  **1 advance/frame** antes disso (relevante p/ starter). Em batalha, 3/frame após o
  Pokémon Center (irrelevante: o estático já foi gerado antes da batalha).
- **Teachy TV aberta:** 313 advances/frame — serve para "queimar" advances rápido até
  perto do alvo e depois esperar o resto na taxa normal. 313 é ímpar: também inverte a
  paridade do advance (útil, ver abaixo).
- **NPCs em movimento, pedras quebráveis, pedregulhos** podem gerar advances extras
  fora de menu. Menu START pausa NPCs, mas o RNG continua avançando — a taxa exata em
  menu/diálogo deve ser **medida** na calibração, não presumida.
- Esperar parado na caixa de diálogo final também avança o RNG (é assim que se mira o
  advance alvo nos gifts).

**Paridade:** esperando só no overworld a 2 advances/frame, só se alcançam advances de
uma paridade (a do estado inicial + delay). Metade dos spreads shiny fica fora de alcance
naquela espera — a espera média até o próximo shiny alcançável dobra. Correções de
paridade (todas só timing/inputs): esperar 1 frame a mais na tela Continue (1/frame)
antes de carregar; abrir a Teachy TV por 1 frame (313, ímpar); ou simplesmente mirar o
próximo shiny da paridade certa. Na rota determinística isso entra na busca do alvo.

---

## 2) Method Static 1 / Method 1: PID, IVs, nature, shiny

Todos os **gift e stationary** de FRLG usam **Static 1 (= Method 1)**: 4 chamadas
consecutivas a `Random()`, sem chamadas descartadas no meio:

```
r1 = Random()   -> PID_lo
r2 = Random()   -> PID_hi        PID = r1 | (r2 << 16)
r3 = Random()   -> IV1: HP = r3&31, Atk = (r3>>5)&31, Def = (r3>>10)&31
r4 = Random()   -> IV2: Spe = r4&31, SpA = (r4>>5)&31, SpD = (r4>>10)&31
nature = PID mod 25
ability slot = PID & 1           (só importa p/ espécies com 2 abilities)
gênero: (PID & 0xFF) vs limiar da espécie
```

**Convenção de advance deste relatório/script:** "advance k" = estado após k iterações
do LCRNG a partir da seed; o Pokémon é gerado pelas 4 chamadas seguintes. Ferramentas
externas podem rotular o mesmo alvo com k ± constante — a calibração do delay absorve isso.

**Shiny:**

```
((TID ^ SID) ^ PID_hi ^ PID_lo) < 8        =>  8/65536 = 1/8192
```

Só o XOR `TID^SID` importa para shininess. O spread (PID/IV/nature) de um dado
(seed, advance) é o mesmo para qualquer estático/gift — o que muda por encontro é
espécie/nível, o *delay* (§3) e filtros de gênero/ability. Exceções fora deste plano:
roaming beast (bug próprio de geração), ovo do Togepi (geração de ovo, outra rotina),
wild/Sweet Scent (Method H, com rerolls de nature).

---

## 3) Método prático em emulador headless frame-accurate (mGBA Python)

### Estado local do mGBA (verificado nesta máquina)
Os bindings Python compilados em `tools/mgba-build` **falham no import** hoje:
`ImportError: ... _pylib.abi3.so: undefined symbol: EReaderScanLoadImageA`.
O esqueleto abaixo segue a API do fonte local inspecionado
(`tools/mgba-src/src/platform/python/mgba/{core,gba,memory,vfs}.py`), mas **não foi
executado** — primeiro é preciso corrigir/recompilar os bindings (ou usar o scripting
Lua do mGBA, que expõe `emu.runFrame()`, `emu.setKeys()`, `emu.read32()` etc.).
Não afirmar fps de fast-forward antes de medir com os bindings funcionando.

### Esqueleto de controle (inputs por frame, memória só leitura)
```python
import mgba.core, mgba.vfs
# Trabalhar sempre sobre COPIAS em work/, nunca sobre original/.
core = mgba.core.load_path("work/firered.gba")
core.load_temporary_save(mgba.vfs.open_path("work/firered.sav", "r"))  # nao grava de volta
core.reset()                      # hard boot deterministico

def frame(keys=()):               # 1 frame com o conjunto de botoes dado
    core.set_keys(*keys)          # ex.: core.set_keys(core.KEY_A)
    core.run_frame()

def wait(n, keys=()):
    for _ in range(n):
        frame(keys)

GRNG = 0x030042D0                 # gRngValue (FireRed ingles) - VALIDAR, ver abaixo
def rng_state():                  # OBSERVACAO apenas; nunca escrever
    return core.memory.u32[GRNG]  # conferir semantica de endereco da MemoryView local

state = core.save_raw_state()     # checkpoint (antes do alvo / antes da title)
# ... tentativa ...
core.load_raw_state(state)        # reset p/ o mesmo estado; variar so a espera
```
Notas: `set_keys` recebe os códigos `KEY_A/KEY_B/KEY_START/...` da classe GBA;
apertar um botão = incluí-lo por ≥1 frame e depois soltar (o jogo lê *newKeys* por frame).
Checkpoint/savestate aqui é só um reset reprodutível para o mesmo estado — o Pokémon
continua sendo gerado pelo jogo a partir de inputs; se a regra do hunt proibir savestate,
os mesmos parâmetros (frame do aperto na title + esperas) podem ser repetidos desde o
hard boot, só custa mais frames por tentativa.

### Validar o endereço de observação (antes de confiar)
`gRngValue = 0x030042D0` é o endereço publicado para o FireRed inglês. Validar nesta
ROM: ler o valor, rodar 1 frame parado no overworld, ler de novo e conferir que o novo
valor é `LCRNG^1` ou `LCRNG^2` do anterior (taxa 1 ou 2/frame conforme o ponto do jogo);
repetir por ~100 frames. Se não bater, o endereço/convenção de leitura está errado —
não prosseguir com a rota determinística até bater.

### Rota A (recomendada): mirar a partir do estado atual
1. Posicionar em frente ao alvo, avançar o diálogo até a **caixa final** (tabela abaixo)
   e fazer checkpoint aí (ou em frente ao alvo, incluindo o diálogo no roteiro de inputs).
2. Ler `S = gRngValue` (observação). Com `rng_calc.py` (funções `spread_at`/`is_shiny`),
   procurar o menor `k > 0` tal que o spread em `LCRNG^k(S)` seja shiny (e passe nos
   filtros opcionais de nature/IV/gênero/ability) **e** `k ≡ delay (mod taxa)` —
   taxa 2 no overworld pós-Pokémon-Center, 1 antes.
3. Esperar `(k - delay)/taxa` frames sem input e apertar A (1 frame) na caixa final.
   Se `k` for grande (filtro exigente), queimar a maior parte com Teachy TV
   (313/frame, descontando abertura/fechamento calibrados) e terminar na taxa normal.
4. Verificar (§3.4). Se errar por `e` advances, corrigir `delay += e` e repetir do
   checkpoint — converge em 1–2 calibrações porque tudo é determinístico.

### Rota B (cega, estilo retail): seed + advance
1. **Calibrar o mapa frame→seed uma única vez** (settings fixas: Sound, Button Mode,
   Text Speed; nenhum input durante a intro): para `n = 0..N`, hard boot, esperar a intro,
   apertar A na title no frame `title0 + n`, e na tela Continue ler `gRngValue`.
   Inverter o LCRNG passo a passo (`state_prev = (state - 0x6073) * inv(0x41C64E6D) mod 2^32`)
   até os 16 bits altos zerarem: isso recupera a seed `0x0000XXXX` e quantos advances já
   passaram desde a semeadura. Guardar `n -> seed`.
2. Escolher alvo (seed do mapa, advance) com `rng_calc.py --seeds mapa.txt`.
3. Tentativa: hard boot → A na title no frame do `n` alvo → esperar na tela Continue
   `c` frames (1 advance/frame; usar `c` para ajustar paridade/total) → carregar o save,
   pular o "Previously on..." com B em roteiro fixo → diálogo até a caixa final →
   esperar até o advance alvo → A final. O total de advances consumidos pelo roteiro
   fixo (load + diálogo) é constante e entra na calibração como um offset único.
4. Sem leitura de memória durante a tentativa; a calibração prévia é que usou observação.

### Delay por tipo de encontro
Define-se **delay `d`** = advances entre o estado no frame do A final e o estado que
gera o PID (nesta convenção, apertar quando faltam `d` advances para o alvo).
`d` é pequeno e constante por encontro/roteiro, mas **deve ser medido** — não há tabela
confiável transferível entre convenções de ferramenta. Referências de ordem de grandeza:
numa ferramenta de emulador citada nas fontes, delay 4 (Eevee) e 3 (Game Corner) na
convenção dela; guias retail apertam o A final "no advance alvo", ou seja, `d ≈ 0` na
convenção deles. Procedimento de medição (vale p/ todos os tipos):
mirar um advance conhecido, obter o Pokémon, identificar o advance realmente atingido
pelo PID/IV/nature obtidos (busca em ±200 advances ao redor do previsto; alargar se
não achar) e fazer `d = advance_atingido - advance_no_aperto`. Repetir 1× para confirmar.

Caixa/ação final por tipo (onde o A final é apertado; o Pokémon é gerado logo em seguida):
- **Gift com diálogo:** última caixa antes da entrega — starters/Magikarp/Hitmons/Lapras:
  caixa de confirmação/entrega (ex.: Magikarp "So, you'll buy it, am I right? YES/NO",
  com o cursor em YES). Eevee (Celadon): sem diálogo — A em frente à Pokébola.
- **Fóssil (Omanyte/Kabuto/Aerodactyl):** "Your fossil is back to life! It was X like I think!"
  (entregar o fóssil, sair e reentrar no lab, salvar ao lado do cientista).
- **Game Corner (Abra/Clefairy/Dratini/Porygon/Pinsir/Scyther):** "So, you want the X? YES/NO".
- **Stationary com diálogo:** Snorlax "It attacked in a grumpy rage!", Hypno, Mewtwo "Mew!".
- **Stationary sem diálogo prévio:** Electrode/Lugia/Deoxys (triângulo) — A em frente;
  aves lendárias: A em frente (gerado antes da caixa de diálogo do cry);
  Ho-Oh: passo para norte no tile final.
Cuidados: vaga livre na party p/ gifts; coins suficientes no Game Corner; remover itens/
pedras e evitar NPCs andando perto do alvo (advances extras); Master Ball só p/ calibrar
captura de stationary (reset devolve a bola).

### Verificação de shiny
- **Visual:** paleta shiny + brilho na entrada da batalha (stationary) ou no summary
  (gift); screenshot como evidência.
- **Numérica:** nature + stats do summary conferem com o spread previsto (IVs do alvo);
  opcionalmente ler o PID da party/inimigo (somente leitura) após validar o endereço
  nesta ROM e conferir a fórmula shiny — sem expor TID/SID no log.
- Se não for shiny, o PID/IV obtido identifica o advance atingido e recalibra o delay;
  nunca "corrigir" o Pokémon — só ajustar timing e repetir do checkpoint/boot.

---

## 4) Cálculos (script próprio, save real, TSV interno)

Método: varredura exata das 65.536 seeds × advances, Method 1, com o `TID^SID` real
lido do save (valor não exibido). Saída completa em `rng-calc-output.txt`.
Validação do parser: o único Pokémon da party no save é shiny pela fórmula com o TSV lido.

### Quantos alvos shiny existem
| janela de advances | média/seed | seeds com ≥1 shiny | total (65.536 seeds) |
|---|---|---|---|
| 1000–5000 (4.001) | 0,487 (teórico 0,488) | 38,5% | 31.902 |
| 1000–10000 (9.001) | 1,101 (teórico 1,099) | 66,5% | 72.144 |

Distribuição por seed (1000–5000): 0 alvos em 61,5% das seeds; 1 em 29,9%; 2 em 7,2%;
3+ em 1,4%. Ou seja: **uma seed isolada geralmente não tem shiny em advances baixos** —
o que salva a rota cega é poder escolher entre muitas seeds alcançáveis (esperar frames
diferentes na title). Esperado por tamanho do conjunto alcançável (janela 1000–5000):
1 seed → 0,49 alvos; 11 seeds → 5,4; 101 seeds (janela ±50 estilo retail) → 49,3;
601 seeds → 293,5. Com ≥11 seeds alcançáveis já é praticamente certo existir alvo;
com 101, há dezenas para escolher nature/IV.

Menor advance shiny por seed (só seeds com hit em 1000–5000): mediana 2.746,
p25 1.839, p75 3.792, p90 4.486. Em 1000–10000: mediana 4.324, p90 8.517.

### Exemplos de alvos (spread genérico — serve p/ qualquer estático/gift)
Atenção: são alvos entre **todas** as seeds de 16 bits; só são utilizáveis na rota cega
se a seed estiver no mapa frame→seed calibrado (§3, rota B). Na rota A eles são
irrelevantes — o alvo é calculado a partir do estado atual. IVs em HP/Atk/Def/SpA/SpD/Spe.

Menor advance (janela 1000–5000), exemplos:
- seed `2F53` adv 1000 — Bashful, 9/27/17/25/25/30 (soma 133)
- seed `7D1E` adv 1000 — Timid, 24/23/17/15/7/19 (105)
- seed `90B6` adv 1001 — Brave, 29/23/31/19/23/17 (142)

Melhores somas de IV shiny (1000–5000):
- seed `9571` adv 1984 — Bold, 29/24/31/27/31/30 (172)
- seed `B249` adv 3575 — Naive, 31/31/26/27/26/28 (169)
- seed `4271` adv 2483 — Bold, 27/24/28/29/31/29 (168)
- seed `C585` adv 1182 — Relaxed, 29/31/23/30/31/21 (165)

Nature útil + soma de IV ≥ 120: 1.867 alvos em 1000–5000 (5,9% dos shiny).
Na rota A, exigir isso eleva a espera média de ~8,2 mil para ~140 mil advances
(~19 min de tempo de jogo a 2/frame; com Teachy TV queimando 313/frame, ~450 frames
de queima + espera fina). Nature específica qualquer: espera média ~205 mil advances.
Shiny "qualquer" continua sendo o alvo certo para velocidade; filtro só se sobrar tempo.

### Espera na rota A (a partir de um estado qualquer)
Gaps entre spreads shiny numa sequência longa (10 milhões de advances, medido):
média 8.264, mediana 5.661, p90 19.293, p99 37.953 advances.
Convertendo (overworld 2/frame, paridade ajustável): mediana ≈ 2.839 frames ≈ 48 s de
jogo; média ≈ 4.096 frames ≈ 69 s; p90 ≈ 9.431 frames ≈ 158 s. Com paridade fixa
(sem ajuste), dobrar os frames. Em fast-forward a 600 fps, a média cai para ~7 s reais
por estático (sem contar diálogo/captura); a 1.800 fps, ~2,3 s.

---

## 5) Plano B — reset cego variando delay (estimativa matemática)

Cada tentativa independente tem p = 1/8192 (variar o delay de 1 frame por tentativa
percorre advances distintos; a distribuição de tentativas até o shiny é geométrica):

- **Mediana: 5.678 tentativas. Média: 8.192. 90%: até 18.862. 95%: 24.540. 99%: 37.724.**

Tempo total = tentativas × frames/tentativa ÷ fps do emulador. Frames/tentativa são
estimativas de roteiro (medir quando os bindings funcionarem); fps idem — tabela
paramétrica (mediana / média, em horas):

| roteiro | 60 fps | 600 fps | 1.800 fps | 6.000 fps |
|---|---|---|---|---|
| gift c/ checkpoint (240 f/tent.) | 6,3 / 9,1 h | 0,63 / 0,91 h | 0,21 / 0,30 h | 0,06 / 0,09 h |
| estático c/ checkpoint+batalha (600 f/tent.) | 15,8 / 22,8 h | 1,58 / 2,28 h | 0,53 / 0,76 h | 0,16 / 0,23 h |
| hard boot completo (2.400 f/tent.) | 63,1 / 91,0 h | 6,3 / 9,1 h | 2,1 / 3,0 h | 0,63 / 0,91 h |

Mesmo no cenário otimista, o plano B custa ~10³–10⁴× o tempo da rota A por estático.
Ele só é o caminho se observação de memória for vetada **e** a calibração da rota B
cega não fechar. Note que variar delay sistematicamente a partir de um checkpoint é,
no fundo, varrer advances um a um pagando o custo de verificação a cada passo —
a rota A faz a mesma varredura aritmeticamente, de graça, antes de apertar o botão.

---

## Riscos e lacunas admitidas
- Bindings Python do mGBA quebrados nesta máquina (erro acima) — esqueleto não executado;
  fps real de fast-forward e frames/tentativa ainda não medidos.
- Endereço `gRngValue` e taxas em menu/diálogo precisam da validação empírica descrita;
  delay exato é por encontro/roteiro e só fecha com 1–2 calibrações no emulador.
- Mapa frame→seed depende de ROM/settings/inputs exatos; qualquer mudança de setting
  salva ou input na intro invalida o mapa.
- Alvos da §4 entre todas as seeds não garantem seed alcançável na rota cega;
  usar `rng_calc.py --seeds <mapa>` após calibrar.

## Fontes (URLs exatas retornadas pela busca)
- Retail RNG — Static Encounter Manip (Timer1, hard boot, settings, caixa final por alvo):
  https://retailrng.com/frlg/beginner/frlgstatic/
- Retail RNG — Perfect IV Static Manip (seed 16-bit como estado 0x0000XXXX, Static 1):
  https://retailrng.com/frlg/advanced/perfect-static-manip/
- Blisy — FRLG Initial Seed (geração de seeds, soft reset inconsistente, settings):
  https://blisy.net/g3/frlg-initial-seed.html
- Pokémon Automation — RNG Manipulation Guide (taxas 1/2/313 por frame, paridade):
  https://pokemonautomation.github.io/Programs/PokemonFRLG/RngManipulationGuide.html
- Pokémon Automation — RNG Helper (setup por alvo, Continue/In-Game advances):
  https://pokemonautomation.github.io/Programs/PokemonFRLG/RngHelper.html
- Pokémon Automation — Gift RNG (fósseis/Game Corner como gift):
  https://pokemonautomation.github.io/Programs/PokemonFRLG/GiftRng.html
- PokémonRNG — FRLG Static RNG em emulador (delay: medir e corrigir):
  https://www.pokemonrng.com/emulator-flrg-stationary-and-gift/
- Smogon — PID/IV Creation (Method 1: [PID][PID][IVs][IVs], extração dos IVs):
  https://www.smogon.com/ingame/rng/pid_iv_creation
- Project Pokémon — Method 1 em stationary/gift RSEFRLG:
  https://projectpokemon.org/home/tutorials/save-editing/using-pkhex/pid-mismatch-origin-game-rsefrlg-pokefinder-r94/
- pokeldn — RNG do FireRed (gRngValue, Timer1 na title, 2 advances/frame):
  https://decryptu.github.io/pokeldn/frlg_rng.html
- pokeldn — ROM map (gRngValue 0x030042D0 no FireRed inglês):
  https://decryptu.github.io/pokeldn/frlg_rom_map.html
- pret/pokefirered — random.h (LCRNG, SeedRng u16):
  https://github.com/pret/pokefirered/blob/master/include/random.h
- ACE notes — delay de emulador Eevee/Game Corner (convenção da ferramenta deles):
  https://pomeg-letterbombers.github.io/pokemon-ace-notes/frlg-jpn-main-route/
- mGBA — Scripting API (runFrame/setKeys/read32, alternativa Lua):
  https://mgba.io/docs/dev/scripting.html
- Estrutura do save Gen 3 (seções, seção 0 = trainer info):
  https://pleaskanworkshop.com/guides/pokemon-gen-3-save-checksums/

## Validação empírica nesta ROM (19/12/2026, pós-pesquisa)
- O endereço publicado `0x030042D0` lê zero nesta ROM/setup — **não usar**.
- Varredura somente-leitura de IWRAM+EWRAM por valores que avançam pelo LCRNG
  (`0x41C64E6D*s+0x6073`) encontrou um único sobrevivente em 12 frames:
  **`gRngValue = 0x03005000`**, avançando **1 advance/frame** parado no lab
  (antes do primeiro Pokémon Center, consistente com a literatura).
- Bindings Python do mGBA funcionam (build local, ver README.md); a rota A
  está destravada. Falta calibrar delay no primeiro estático/gift.
