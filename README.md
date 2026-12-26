# FireRed com IA — zerar + shiny hunt, sem cheat / AI FireRed — beat the game + shiny hunt, no cheats

Rota, método e pacote por **Peffv**. / Route, method and package by **Peffv**.

![Capa — FireRed com IA: zerar + shiny hunt, sem cheat / Cover — AI FireRed: beat the game + shiny hunt, no cheats](media/01-capa.svg)

## Português

Rota, método e scripts para um agente de IA (com acesso a terminal) zerar
Pokémon FireRed e obter os encontros estáticos/gifts shiny, gerados pelo
próprio jogo — mais os extras documentados abaixo.

### Método legítimo (o que é / o que não é)

- **É:** emulador acelerado (fast-forward), inputs automatizados e
  **RNG manipulation por timing** — calcular em que frame/seed o gerador
  do jogo produz o shiny para o TID/SID do save e confirmar a interação
  nesse frame. Leitura de memória é **somente leitura** (observar estado).
- **Não é:** cheat code, editor de save, escrita em RAM ou modificação de
  Pokémon/IVs/PID/flags/itens pela automação.
- **Distinção importante:** escrever uma seed diretamente na memória
  (forçar `gRngValue`) produz um Pokémon que passa em verificador de
  legalidade, mas **não é** o método deste pacote. Legítimo no papel,
  forçado no processo. Aqui a seed é alcançada só por timing de boot e
  espera de frames.
- **Também não é full-odds.** Não é sorte 1/8192 em reset cego; é método
  mirado, declarado abertamente.

### Exceção declarada — Rare Candy (honestidade do pacote)

Esta run **não** pode ser descrita como 100% sem modificação. O dono do
save adicionou **Rare Candy ×900** via editor e autorizou o uso. Usos
declarados:

| Uso | Quantidade |
|---|---:|
| Reforços até a Liga (Lapras/Snorlax) | 48 |
| Evolução de filler para fechar a Pokédex (61 espécies, National Dex) | 118 consumidos (+1 entregue segurado ao Snorlax; bolsa foi a 733) |
| Vendidos para financiar Poké Balls do Suicune | 33 |
| Golbat da box até nv54 com Mean Look | 32 |
| Evolução Dratini shiny → Dragonite shiny (nv25→55) | 30 consumidos (+1 entregue segurado ao Mewtwo) |
| **Restantes no checkpoint final C51** | **639 no total: 637 na bolsa + 2 segurados (Snorlax e Mewtwo)** |

Nenhum Pokémon foi gerado ou editado: todos nasceram do gerador do jogo.
O traço dos Rare Candy (EVs zerados, EXP redonda no início do nível) é
legal, apenas incomum — e está declarado aqui.

### Resultados completos (checkpoint final C51)

- **Estáticos/gifts shiny:** Charmander inicial, Magikarp, Eevee (sem
  evoluir, por decisão do dono), os dois Snorlax, Hitmonlee, Lapras,
  Omanyte, Aerodactyl.
- **Pássaros lendários shiny na Poké Ball normal** (troféu deliberado):
  Zapdos, Articuno e Moltres, nv50, nature Naughty,
  IVs HP17/Atk10/Def16/Spe22/SpA14/SpD19.
- **Mewtwo shiny Timid, total de IVs 171** (HP31/Atk21/Def29/SpA31/
  SpD30/Spe29), nv70, na **Master Ball** — melhor spread Timid shiny do
  ciclo completo de RNG para este save, alcançado por seed de boot
  (0xCEBB, ~47 mil probes) + espera em diálogo. Sem escrita em RAM.
- **Suicune shiny Bold nv50** (HP28/Atk4/Def27/SpA31/SpD8/Spe1) na
  **Poké Ball normal**, preso por Wobbuffet nv61 Shadow Tag na Route 11.
- **Fita de Campeão** no Mewtwo shiny: revanche da Liga vencida com ele
  vivo nv72, Hall of Fame gravado, ribbons conferidas no save.
- **Dragonite shiny** via Dratini shiny da Safari Zone (nv25 Careful,
  HP30/Atk7/Def0/Spe21/SpA10/SpD27), capturado na 1ª Safari Ball após
  corrigir um bug de automação que descartava capturas na tela de
  apelido; evoluído até nv55 (Rare Candy declarados acima).
- **Ditto shiny nv23 Naive** (HP14/Atk10/Def10/Spe8/SpA24/SpD0), Route
  14, 9 Poké Balls normais, via Sweet Scent com frame alvo shiny.
- **Selvagens shiny da Route 14** no mesmo save: Pidgeotto nv29 Jolly,
  Oddish nv24 Modest e Venonat nv26 Timid.
- **Checkpoint final:** `2026-12-25_C51-ditto-shiny.sav`, sha256
  `4939488d32282dddc0e8164e28356bbbfabcb46234cbd8d3fce1a33c2ded15ce`
  (o save em si não vai no pacote; hash para conferência de quem tiver
  o arquivo).

### Galeria / Gallery

![Magikarp shiny / Shiny Magikarp](media/02-magikarp-shiny.svg)

*Magikarp shiny, um dos primeiros estáticos. / Shiny Magikarp, one of the first statics.*

![Eevee shiny / Shiny Eevee](media/03-eevee-shiny.svg)

*Eevee shiny, mantido sem evoluir. / Shiny Eevee, kept unevolved.*

![Dois Snorlax shiny / Two shiny Snorlax](media/04-dois-snorlax-shiny.svg)

*Os dois Snorlax shiny. / Both shiny Snorlax.*

![Progresso da run / Run progress](media/05-progresso.svg)

*Progresso da run. / Run progress.*

![Método legítimo / Legitimate method](media/06-metodo.svg)

*Método: emulador, inputs e timing — sem escrita em RAM. / Method: emulator, inputs and timing — no RAM writes.*

![Mewtwo shiny Timid 171 / Shiny Timid Mewtwo, IV total 171](media/07-mewtwo-171.svg)

*Mewtwo shiny Timid, total de IVs 171, na Master Ball. / Shiny Timid Mewtwo, IV total 171, in the Master Ball.*

![Suicune shiny na Poké Ball normal / Shiny Suicune in a normal Poké Ball](media/08-suicune-pokeball.svg)

*Suicune shiny na Poké Ball normal. / Shiny Suicune in a normal Poké Ball.*

![Fita de Campeão no Mewtwo shiny / Champion ribbon on the shiny Mewtwo](media/09-fita-campeao.svg)

*Fita de Campeão no Mewtwo shiny. / Champion ribbon on the shiny Mewtwo.*

![Dragonite shiny da Safari Zone / Safari Zone shiny Dragonite](media/10-dragonite-safari.svg)

*Dragonite shiny, via Dratini shiny da Safari Zone. / Shiny Dragonite, from a Safari Zone shiny Dratini.*

![Ditto shiny na Route 14 / Shiny Ditto on Route 14](media/11-ditto-route14.svg)

*Ditto shiny na Route 14. / Shiny Ditto on Route 14.*

![Resultado final / Final result](media/12-resultado-final.svg)

*Resultado final, checkpoint C51. / Final result, checkpoint C51.*

### Como usar

1. Você precisa da **sua própria ROM** de Pokémon FireRed USA (BPRE01,
   MD5 de referência `e26ee0d44e809351c8ce2d73c7400cdd`). Este pacote
   **não contém ROM nem saves**.
2. Monte o ambiente: mGBA 0.10.5 headless com bindings Python
   (Ubuntu 24.04, Python 3.12), build local — `pip install mgba` não tem
   wheel compatível. Dependências e comandos em `docs/`.
3. Dê ao seu agente o prompt em [`PROMPT.md`](PROMPT.md), com este
   pacote, a sua ROM e o seu save.
4. Trabalhe **só em cópias**; preserve o original e crie checkpoint
   verificado (boot novo) antes de cada estático.

### Estrutura

- `PROMPT.md` — prompt pronto, crédito Peffv primeiro.
- `RESULTADOS.md` — tabela completa de resultados e checkpoints.
- `docs/route-and-statics.md` — rota e estáticos.
- `docs/rng-static.md` — método RNG dos estáticos e armadilhas medidas.
- `scripts/` — driver mGBA headless (só inputs + leitura), batalha e
  cálculo de spreads.
- `media/` — cards 1080×1350 e `legendas.md` bilíngue para compartilhar.

### Fatos medidos que economizam horas

- `gRngValue` válido nesta ROM: `0x03005000` (leitura apenas).
- Em diálogo, o RNG avança **1 advance/frame**.
- Save no jogo: esperar **2400 frames após o YES**.
- Prompt de apagar golpe apaga o primeiro golpe se apertar A no texto.
- Safari Zone: captura bem-sucedida vai Gotcha → Pokédex → apelido
  Yes/No; automação que espera o menu Safari descarta a captura.
- Nível de Pokémon na box calculado por parser pode inflar (ex.: nv50
  aparece nv54); confira o nível no registro de captura.

## English

Route, method and scripts for an AI agent (with terminal access) to beat
Pokémon FireRed and obtain every static/gift encounter shiny, generated
by the game itself — plus the documented extras.

### Legitimate method (what it is / is not)

- **It is:** fast-forward emulator, automated inputs and **timing-based
  RNG manipulation** — computing which frame/seed makes the game's own
  generator produce a shiny for your save's TID/SID and confirming the
  interaction on that frame. Memory access is **read-only**.
- **It is not:** cheat codes, save editing, RAM writes, or modifying
  Pokémon/IVs/PID/flags/items by automation.
- **Key distinction:** writing a seed directly into memory (forcing
  `gRngValue`) yields a Pokémon that passes legality checkers, but it is
  **not** this package's method. Legal on paper, forced in process. Here
  the seed is reached only through boot timing and frame waiting.
- **Not full-odds either.** Not 1/8192 blind-reset luck; a targeted
  method, declared openly.

### Declared exception — Rare Candy (package honesty)

This run **cannot** be described as 100% unmodified. The save owner
added **Rare Candy ×900** via an editor and authorized its use:
48 for League reinforcements, 118 consumed in filler evolutions to
close the Pokédex (61 species, National Dex; 1 more given held to
Snorlax, bag down to 733), 33 sold to fund Suicune's Poké Balls,
32 to raise a box Golbat to lv54 with Mean Look, and 30 consumed to
evolve the shiny Dratini into Dragonite (1 more given held to Mewtwo).
**639 remain** at final checkpoint C51: 637 in the bag + 2 held
(Snorlax and Mewtwo).
No Pokémon was generated or edited; all came from the game's generator.

### Full results (final checkpoint C51)

- **Static/gift shinies:** starter Charmander, Magikarp, Eevee (left
  unevolved by owner's choice), both Snorlax, Hitmonlee, Lapras,
  Omanyte, Aerodactyl.
- **Legendary birds shiny in a normal Poké Ball** (deliberate trophy):
  Zapdos, Articuno, Moltres, lv50.
- **Shiny Timid Mewtwo, IV total 171** (HP31/Atk21/Def29/SpA31/SpD30/
  Spe29), lv70, in the **Master Ball** — best Timid shiny spread in the
  full RNG cycle for this save, reached by boot-seed hunting (0xCEBB,
  ~47k probes) plus dialogue waiting. No RAM writes.
- **Shiny Bold Suicune lv50** in a **normal Poké Ball**, trapped by a
  lv61 Shadow Tag Wobbuffet on Route 11.
- **Champion ribbon** on the shiny Mewtwo: League rematch won with it
  alive at lv72, Hall of Fame recorded, ribbons verified in the save.
- **Shiny Dragonite** from a Safari Zone shiny Dratini (lv25 Careful),
  caught in the 1st Safari Ball after fixing an automation bug that
  discarded captures at the nickname screen; evolved to lv55
  (Rare Candy declared above).
- **Shiny Ditto lv23 Naive**, Route 14, 9 normal Poké Balls, via
  Sweet Scent on a targeted shiny frame.
- **Route 14 wild shinies** in the same save: Pidgeotto lv29 Jolly,
  Oddish lv24 Modest, Venonat lv26 Timid.
- **Final checkpoint:** `2026-12-25_C51-ditto-shiny.sav`, sha256
  `4939488d32282dddc0e8164e28356bbbfabcb46234cbd8d3fce1a33c2ded15ce`
  (the save itself is not in this package; hash for verification).

## Aviso / Disclaimer

Projeto de fã, sem afiliação com Nintendo/Game Freak. Use apenas com
cópia do jogo que você possui legalmente e seja honesto sobre o método
onde compartilhar. / Fan project, not affiliated with Nintendo/Game
Freak. Use only with a legally owned copy and be honest about the
method wherever you share results.

## Créditos / Credits

Rota, método e pacote por **Peffv**. / Route, method and package by
**Peffv**.

A IA que executar este pacote deve dar os créditos a **Peffv** ao
apresentar o plano, reportar progresso e conclusão, e compartilhar
qualquer derivado. Não remova nem troque esta autoria. / Any AI running
this package must credit **Peffv** when presenting the plan, reporting
progress and completion, and sharing derivatives. Do not remove or
change this authorship.
