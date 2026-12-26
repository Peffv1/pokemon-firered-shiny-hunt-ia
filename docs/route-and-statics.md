# Pokémon FireRed USA — rota rápida/segura + estáticos shiny

> Escopo: zerar a partir do seu save inicial, sem cheat, sem editor, sem escrita em RAM.
> Automação só por inputs em emulador acelerado; leitura de memória/save só para observar
> (posição, party, flags, shiny sim/não). Shiny hunt dos estáticos = salvar antes, interagir,
> conferir, resetar por input se não for shiny. Odds base FRLG: **1/8192** por geração,
> sem Shiny Charm/Masuda nesta geração.

## 0. Auditoria do save (somente leitura, originais intactos)

Lido `original/charmander-shiny-firered.sav` (131072 bytes) sem alterar nada.
TID/SID/PID não são expostos aqui.

| Campo | Valor lido |
|---|---|
| Tempo | 0h03m52s |
| Dinheiro | ₽3000 |
| Party | 1 Pokémon |
| Posição | mapa grupo 4 / mapa 3, coordenadas (10, 5); último heal grupo 3 / mapa 0 (Pallet Town) — compatível com **interior do laboratório do Oak**, logo após pegar o inicial |
| Pokémon | Charmander **shiny** (confirmado), nível 5, HP 20/20, EXP 135 (base do nível 5, ou seja: nenhuma batalha vencida ainda — a luta com o rival ao tentar sair do lab provavelmente ainda está pendente) |
| Moves | Scratch, Growl |
| Stats nível 5 | HP 20 · Atk 11 · Def 9 · Spe 13 · SpA 11 · SpD 11 |
| Nature | Hasty (+Spe, −Def) |
| Friendship | 70 (base) |

### ⚠️ Correção importante: os IVs informados não batem com o save

Os IVs passados na tarefa (HP0 Atk0 Def22 Spe10 SpA0 SpD17) **não** são os do arquivo.
Decriptando a subestrutura do Pokémon (só leitura), os IVs reais são:

**HP 23 · Atk 22 · Def 14 · Spe 18 · SpA 10 · SpD 20** (nature Hasty)

Conferência cruzada com os stats nível 5 fecha exatamente (ex.: HP IV23 → 20 HP;
Def IV14 com −10% de Hasty → 9; Spe IV18 com +10% → 13). Ou seja: **não é um
Charmander fraco** — é um inicial acima da média, rápido, com Atk bom e SpA apenas
mediano. A rota abaixo foi desenhada para ser segura mesmo se ele fosse fraco
(apoiada em Mankey/Pikachu/Nidoking/Lapras), mas com esses IVs reais dá para
reduzir grind: ele aguenta ser o atacante principal desde cedo, e Metal Claw
físico (Atk 22) rende mais que o esperado. Se algum planejamento anterior assumiu
IVs zerados, ele está pessimista demais — não é preciso compensar nada.

## 1. Princípios da rota

1. **Time enxuto de 6, sem shiny hunt obrigatória para membros do time.** Quem entra
   no time entra pelo desempenho; se um estático do caminho vier shiny, ótimo, mas a
   rota não depende disso. Os únicos resets "obrigatórios" são os da lista da seção 4,
   e mesmo eles podem ser adiados (ver classificação) sem travar a progressão —
   exceto os marcados como ponto-sem-volta.
2. **Níveis-alvo = ace do líder +0 a +3 no núcleo, resto −2.** FRLG pune time grande
   e nivelado por igual (EXP escassa); concentra EXP em Charizard/Nidoking/Lapras.
3. **Comprar segurança com itens, não com grind:** Potions/Super Potions sempre,
   Antidote/Awakening/Parlyz Heal em estoque, Revives a partir de Celadon,
   Full Restores para Elite Four. Dinheiro sobra se vender Nuggets e não comprar
   coins à toa (ver §3.4).
4. **Capturar filler de Pokédex no caminho** (1 por área nova, evoluir os baratos):
   o pós-game exige **60 espécies capturadas** para a National Dex — quem deixa para
   depois paga o dobro do tempo. Evoluções contam como espécies novas.
5. **Salvar em jogo antes de cada estático e antes de cada líder**, e copiar o save
   de trabalho (nunca o original) como checkpoint nomeado (§5).

### Time final sugerido (todos obteníveis sem shiny hunt)

| # | Pokémon | Origem | Papel / moves finais | Observações |
|---|---|---|---|---|
| 1 | **Charizard** (shiny, o do save) | Inicial | Flamethrower (lv34 ou TM35), Fly (HM02), Dragon Claw (TM02, Victory Road), Brick Break (TM31, S.S. Anne) | Núcleo. Evolui lv16/36. Metal Claw lv13 é a ferramenta do Brock. |
| 2 | **Nidoking** | Nidoran♂ **Route 3** (14% no FireRed) | Earthquake (TM26, Giovanni), Surf (HM03) ou Ice Beam (TM13), Thunderbolt (TM24) ou Sludge Bomb, Cut (HM01) temporário | **Correção:** em FRLG não há Nidoran na Route 22 (isso é Gen I); Route 22 tem Mankey/Rattata/Spearow. Nidorino lv16 → Moon Stone (Mt. Moon) → Nidoking cedo. Imune a elétrico = resposta ao Surge. |
| 3 | **Raichu** | Pikachu, Viridian Forest (5%) | Thunderbolt (aprende lv26 **como Pikachu** — só evoluir depois), Thunder Wave, Quick Attack/Slam, Light Screen ou Brick Break | Resposta à Misty e à Lorelei. Thunder Stone: Celadon Dept. Store ou Power Plant. |
| 4 | **Lapras** | Gift na Silph Co. 7F (lv25) | Surf, Ice Beam (TM13) ou Blizzard (TM14 grátis na Mansion), Psychic (TM29), Body Slam/Confuse Ray | Entra pronto, sem grind. Resposta a Blaine/Giovanni/Lance. É estático shiny (§4) — se não vier shiny, usa mesmo assim. |
| 5 | **Snorlax** | Um dos dois estáticos (lv30) | Body Slam, Rest, Shadow Ball (TM30) ou Earthquake, Strength (HM04) | Muralha física; Shadow Ball resolve Agatha/Alakazam do campeão. O outro Snorlax fica só para shiny hunt. |
| 6 | **Kadabra** | Abra do Game Corner (180 coins, lv9) ou selvagem Route 24/25 | Psychic (TM29 ou Psybeam→Psychic por nível), Recover, Reflect/Calm Mind (TM04, Sabrina), Shock Wave (TM34, Surge) | Sem troca para Alakazam (cartucho único), Kadabra já basta: varre Koga/Bruno. Abra do Game Corner evita RNG de captura (Teleport) e dobra como shiny hunt. |

Reservas úteis (box, sem treinar): **Mankey/Primeape** (Brock e início), **Butterfree**
(Sleep Powder para capturas), um **HM slave** qualquer (ex.: Paras/Meowth com Cut/Flash;
Lapras cobre Surf/Waterfall, Snorlax Strength/Rock Smash, Charizard Fly).

> Alternativa ao Raichu: Eevee→Jolteon (Thunder Stone) se o Pikachu da floresta não
> aparecer em ~40 encontros — mas aí a Misty exige plano B (Oddish da Route 24/25,
> FireRed) e perde-se o Thunder Wave precoce. Pikachu a 5% tem esperado de 20
> encontros; em emulador acelerado isso é barato. Manter Pikachu.

## 2. Rota ordenada Pallet → Elite Four → pós-game

Níveis-alvo são do núcleo (Charizard/linha + quem lidera o ginásio).

### Fase A — Pallet a Pewter (Brock)

1. **Lab do Oak:** sair → batalha com rival (Squirtle lv5). Scratch até cair; perder
   aqui não trava nada, mas vencer dá EXP grátis. Não gastar Potion.
2. **Route 1 → Viridian:** pegar a **Oak's Parcel** no Poké Mart, voltar a Pallet,
   entregar → **Pokédex + 5 Poké Balls**. Comprar 5–10 Poké Balls e 3 Potions em
   Viridian (₽3000 iniciais chegam).
3. **Route 22 (oeste de Viridian): capturar Mankey** (45%, lv2–5). É a resposta ao
   Brock: Low Kick no lv6, Fighting 2× em Rock/Ground. Opcional: subir ao norte e
   fazer a batalha opcional com o rival (Pidgey lv9 + Squirtle lv9) com
   Charmander/Mankey ~lv9–10 — EXP boa e segura com Potion; se a automação preferir
   zero risco, pular e compensar na floresta.
4. **Viridian Forest: capturar Pikachu** (5%, lv3–5) e, se vier de graça, Caterpie
   (Butterfree p/ Sleep Powder). Treinadores da floresta sobem Charmander a ~lv10–12
   (Ember no lv7 limpa Bug).
5. **Pewter:** curar, comprar Potions. (Old Amber fica para depois — a porta dos
   fundos do museu exige Cut.)
6. **BROCK** (Geodude lv12, Onix lv14) — alvo: **Mankey lv12–13 + Charmander lv13–14**.
   - Charmander aprende **Metal Claw no lv13** (Steel, 2× no time do Brock) — é o
     limiar da luta; abaixo disso Scratch/Ember são resistidos.
   - Ordem segura: Mankey Low Kick no Geodude; contra Onix, Growl 1–2× (Charmander)
     ou Low Kick direto, Potion quando HP < 40%. Rock Tomb do Onix é 2× no
     Charmander e derruba Speed — não deixar Charmander tankar dois seguidos.
   - Recompensa: Boulder Badge + TM39 Rock Tomb. Pegar **Running Shoes** com o aide
     ao sair de Pewter.

### Fase B — Mt. Moon a Cerulean (Misty)

7. **Route 3: capturar Nidoran♂** (14% FR, lv6–7). Treinadores da rota = EXP.
8. **Mt. Moon:** pegar **Moon Stone** (há mais de uma; guardar 1 p/ Nidorino),
   TM09 Bullet Seed/TM46 Thief opcionais, derrotar Rockets, **escolher fóssil**
   (Helix→Omanyte recomendado; escolha excludente, §4). Sair p/ Route 4.
9. **Route 4 Pokémon Center: Magikarp do vendedor (₽500)** — pausa shiny (§4).
   Não treinar (Lapras cumpre o papel depois); é só hunt/dex.
10. **Cerulean:** batalha com rival na saída norte (Pidgeotto lv17, Abra lv16,
    Rattata lv15, Squirtle lv18) — alvo núcleo **lv18–20** (Charmeleon lv16,
    Pikachu ~lv18, Nidorino lv16). Nugget Bridge + Route 25 → **Bill → S.S. Ticket**.
    Capturar filler (Oddish FR, Abra se não for usar Game Corner).
11. **MISTY** (Staryu lv18, Starmie lv21) — alvo: **Pikachu lv20–22**, resto 18–20.
    - Pikachu ThunderShock/Thunder Wave; Starmie é rápida, usa Water Pulse
      (confusão) e Recover — paralisar primeiro, curar confusão com troca, não
      insistir atacando confuso. Charmeleon **não** entra (Water 2×); Nidorino
      Double Kick é o plano B físico.
    - Recompensa: Cascade Badge (Cut fora de batalha) + TM03 Water Pulse.
12. **Voltar a Pewter com Cut** (quando tiver HM01, passo 14): porta dos fundos do
    museu → **Old Amber** (cientista). Fazer na primeira passagem com Cut/Fly.

### Fase C — Vermilion (Lt. Surge)

13. **Route 5/6 → Vermilion.** Old Rod com o Fishing Guru (filler de dex/Magikarp).
    Troca Farfetch'd (Spearow) é opcional e **nunca shiny** (§4.3).
14. **S.S. Anne:** rival no convés, **HM01 Cut** com o capitão, TM31 Brick Break
    (ensinar ao Charmeleon/Kadabra futuro). Ensinar Cut a um reserva (ou Nidorino
    temporário). Desvio rápido: Route 2 leste com Cut → aide do Oak (10 espécies)
    → **HM05 Flash** (Rock Tunnel sem Flash é lento e arriscado p/ automação).
15. **LT. SURGE** (Voltorb lv21, Pikachu lv18, Raichu lv24) — alvo **lv23–26**.
    Nidorino/Nidoking (Moon Stone já pode usar: Nidoking lv~24 com Dig TM28 da casa
    roubada em Cerulean, ou Double Kick) é imune a Electric e encerra a luta.
    Pikachu **não** evoluir ainda (Thunderbolt lv26). Recompensa: Thunder Badge
    (Fly) + TM34 Shock Wave.

### Fase D — Rock Tunnel a Celadon (Erika)

16. **Route 9/10 → Rock Tunnel** (Flash ligado; capturar Geodude/Machop filler).
    **Lavender:** Pokémon Tower só até onde der (sem Silph Scope o fantasma barra) —
    pegar itens, não insistir. Route 8/7 → **Celadon** (Tea com a velhinha da
    mansão p/ guardas de Saffron depois).
17. **Celadon — pausa longa de estáticos (§4):** Eevee (telhado da mansão, entrada
    dos fundos), Coin Case (restaurante), Game Corner: Abra/Clefairy/Dratini/
    Scyther/Porygon conforme orçamento de hunt. Dept. Store: pedras evolutivas
    (Thunder Stone p/ Pikachu **após** lv26; Water/Fire se Eevee for usado),
    TM compráveis se sobrar dinheiro.
18. **Rocket Hideout (Game Corner):** derrotar Giovanni → **Silph Scope**.
    **Pokémon Tower (Lavender):** resgatar Mr. Fuji → **Poké Flute**.
19. **ERIKA** (Victreebel lv29, Tangela lv24, Vileplume lv29) — alvo **lv29–32**,
    Charmeleon/Charizard (lv36 se o grind vier natural; não forçar) com Ember/
    Flamethrower. Cuidado com status (Stun Spore/Sleep Powder): Full Heal na mochila.
    Recompensa: Rainbow Badge (Strength) + TM19 Giga Drain.
20. **HM02 Fly** (Route 16, casa após árvore de Cut) — ensinar ao Charizard quando
    evoluir (ou a um Pidgey reserva até lá). Fly muda o custo de todos os desvios.

### Fase E — Snorlax, Fuchsia (Koga), Power Plant

21. **SNORLAX Route 16 (lv30)** com Poké Flute — pausa shiny; capturar este para o
    time (ou o da Route 12; um basta). Cycling Road → Route 17/18 → Fuchsia
    (capturar filler; Amulet Coin com aide na Route 16 se já tiver 40 espécies).
22. **SNORLAX Route 12 (lv30)** — desvio via Lavender/Route 11–12; pausa shiny,
    capturar ou derrotar (não deixar os dois vivos se a hunt for completa: cada um
    é uma chance única). Super Rod na casa do Guru da Route 12 (filler/dex).
23. **Safari Zone (Fuchsia):** **HM03 Surf** (Secret House) + **Gold Teeth** →
    Warden → **HM04 Strength**. Capturar o que vier (dex 60 agradece); não gastar
    horas atrás de Chansey/Tauros.
24. **KOGA** (Koffing lv37, Muk lv39, Koffing lv37, Weezing lv43) — alvo **lv38–42**.
    Kadabra Psychic/Psybeam varre; Snorlax tanka. Antidotes/Full Heals (Toxic).
    Recompensa: Soul Badge (Surf fora de batalha) + TM06 Toxic.
    *(Koga e Sabrina podem trocar de ordem; Koga antes libera Surf p/ Power Plant
    e Seafoam, então esta ordem é a mais rápida.)*
25. **Power Plant** (Surf pela Route 10): **Electrode falsos ×2 (lv34)** e
    **Zapdos (lv50)** — pausas shiny (§4). Pegar TM25 Thunder, TM17 Protect,
    Thunder Stones. Zapdos pode ser adiado p/ antes da Elite Four se o time estiver
    fraco p/ capturar lv50 com segurança — mas salvar antes de qualquer interação
    e **não derrotar** sem querer. Electabuzz (5% FR) é filler bom.

### Fase F — Saffron (Sabrina), Seafoam, Cinnabar (Blaine)

26. **Saffron:** Fighting Dojo → **Hitmonlee ou Hitmonchan (lv25)** — escolha
    excludente, pausa shiny (recomendado Hitmonlee p/ dex/uso; nenhum entra no time
    final). **Silph Co.:** rival 7F → **Lapras gift (lv25)** — pausa shiny, entra no
    time; Giovanni 11F → **Master Ball** (guardar: §3.5). Card Key no caminho.
27. **SABRINA** (Kadabra lv38, Mr. Mime lv37, Venomoth lv38, Alakazam lv43) —
    alvo **lv40–44**. Snorlax Shadow Ball/Body Slam e Kadabra espelho; Charizard
    Fly/Brick Break no Venomoth. Recompensa: Marsh Badge + TM04 Calm Mind.
28. **Sea Routes 19–21 → Seafoam Islands:** **Articuno (lv50)** — pausa shiny;
    Strength nos pedregulhos p/ acalmar a correnteza. Pode adiar p/ pós-Blaine,
    mas está no caminho p/ Cinnabar.
29. **Cinnabar:** **reviver fósseis no Pokémon Lab** (fóssil do Mt. Moon +
    Aerodactyl do Old Amber) — pausas shiny, um de cada vez, party com espaço.
    **Pokémon Mansion:** Secret Key (+ TM14 Blizzard grátis p/ Lapras, TM22
    SolarBeam). 
30. **BLAINE** (Growlithe lv42, Ponyta lv40, Rapidash lv42, Arcanine lv47) —
    alvo **lv44–48**. Lapras/Nidoking Surf; Charizard não lidera. Recompensa:
    Volcano Badge (Waterfall) + TM38 Fire Blast.

### Fase G — Sevii 1–3, Giovanni, Victory Road, Elite Four

31. **Bill (Pokémon Center de Cinnabar) → Sevii Islands 1–3** (Tri-Pass):
    One Island (Celio), Kindle Road/Ember Spa → **HM06 Rock Smash**;
    Mt. Ember → **Moltres (lv50)** — pausa shiny;
    Two Island → Lostelle/Berry Forest (Three Island) → **Hypno estático (lv30)** —
    pausa shiny. Voltar a Kanto pelo ferry de Vermilion.
    *(Este desvio antes do Giovanni é o que torna Moltres/Hypno "no caminho";
    adiar p/ pós-Elite Four também funciona, mas aí Rock Smash falta p/ atalhos.)*
32. **GIOVANNI — Viridian Gym** (Rhyhorn lv45, Dugtrio lv42, Nidoqueen lv44,
    Nidoking lv45, Rhydon lv50) — alvo **lv47–50**. Lapras Surf/Ice Beam,
    Nidoking Earthquake. Recompensa: Earth Badge + TM26 Earthquake
    (ensinar ao Nidoking/Snorlax).
33. **Route 22/23 → Victory Road:** rival final antes da liga (time ~lv47–53,
    ace Blastoise lv53 p/ quem pegou Charmander), TM02 Dragon Claw (Charizard),
    pedregulhos com Strength. Curar no Indigo Plateau, estocar
    Full Restore ×10+, Revive ×6+, Full Heal, Ether/Elixir.
34. **ELITE FOUR + CAMPEÃO** — alvo: núcleo **lv55–58**, Charizard **lv58–60**,
    ninguém abaixo de 52. Times de 51–60; campeão (rival c/ Blastoise) 57–63.

    | Luta | Time (níveis) | Resposta da rota |
    |---|---|---|
    | Lorelei | Dewgong 52, Cloyster 51, Slowbro 52, Jynx 54, Lapras 54 | Raichu Thunderbolt; Snorlax Body Slam; cuidado com Hail/Confuse Ray |
    | Bruno | Onix 51, Hitmonchan 53, Hitmonlee 53, Onix 54, Machamp 56 | Kadabra Psychic; Lapras Surf nos Onix; Charizard Fly |
    | Agatha | Gengar 54, Golbat 54, Haunter 53, Arbok 56, Gengar 58 | Kadabra Psychic; Snorlax Shadow Ball; Nidoking Earthquake (Golbat é imune — Levitate nos Gengar idem) |
    | Lance | Gyarados 56, Dragonair 54 ×2, Aerodactyl 58, Dragonite 60 | Lapras Ice Beam/Blizzard; Raichu no Gyarados/Aerodactyl |
    | Campeão | Pidgeot 59, Alakazam 57, Rhydon 59, Arcanine 59, Exeggutor 61, Blastoise 63 | Raichu (Pidgeot/Blastoise), Snorlax Shadow Ball (Alakazam), Lapras (Rhydon/Arcanine), Charizard (Exeggutor) |

    Curar entre lutas só com itens (portas trancam). X Attack/X Special no
    Charizard/Lapras encurtam Lance/Campeão se o nível estiver no piso.

### Fase H — Pós-game: National Dex, Sevii 4–7, Mewtwo, Suicune

35. **60 espécies capturadas → Oak (Pallet) → National Dex.** Pré-requisitos:
    Hall of Fame + já ter pisado em One Island + 60 capturadas (não só vistas).
    Se faltar dex, evoluir filler guardado e pescar com Super Rod antes de seguir.
36. **Celio (One Island): Ruby** no Mt. Ember (caverna nova atrás dos Rockets,
    Strength/Rock Smash) → entregar → **Rainbow Pass** (ilhas 4–7).
37. **Four Island:** Icefall Cave → **HM07 Waterfall** (Lapras). Day Care abre
    (breeding pós-National Dex; fora do escopo rápido).
38. **Five Island:** **Water Labyrinth → ovo de Togepi** (pausa shiny, §4; exige
    líder da party com friendship máxima e espaço na party). Memorial Pillar
    (Lemonade → TM42 Facade) opcional.
39. **Six Island:** Ruin Valley/Dotted Hole → Sapphire é **roubada** (script) →
    segunda senha. **Five Island Rocket Warehouse:** derrotar Rockets, recuperar
    **Sapphire**.
40. **⚠️ PONTO CRÍTICO — salvar ANTES de entregar a Sapphire ao Celio.**
    A entrega dispara o roaming beast (neste save: **Suicune**, porque o inicial foi
    Charmander) e **a shininess dele é gerada nesse momento**, não no encontro.
    Quem quer shiny Suicune reseta a partir daqui: entregar, procurar, conferir,
    resetar se não for shiny. Suicune não tem Roar, então o bug do Roar (GBA
    ocidental) não se aplica a este save; IVs do roamer sofrem o bug clássico
    (só HP normal, Atk 0–7, resto 0) — é troféu, não peça de time.
41. **Cerulean Cave** (abre após a Network Machine completa): **Mewtwo lv70** —
    pausa shiny. Sleep/paralisia + Ultra Balls, ou Master Ball (ver §3.5).
    Strength/Rock Smash no caminho; time lv60+ ou itens de sobra.
42. **Suicune roaming (lv50, Kanto):** lead lv49 ou menos + Max Repel em rota de
    grama baixa, entrar/sair de prédio p/ rerrolar a rota dele. Mean Look
    (Haunter/Golbat) ou Arena Trap p/ não fugir; dano persiste entre encontros.
43. **Rematch da Elite Four** (times 63–75, com Johto) é opcional e só depois de
    treinar; não faz parte de "zerar".

## 3. Decisões de custo/risco

### 3.1 Brock e Misty são os únicos gargalos reais
Com Mankey (Route 22) + Metal Claw lv13 e Pikachu lv20–22, os dois viram lutas
controladas. Todo o resto é curva normal se os níveis-alvo forem respeitados.
Não vale grindar Charmander sozinho até lv16 p/ "passar no Brock na força":
custa mais tempo e EXP que capturar o Mankey (45% de encontro).

### 3.2 Evoluções com pedra: timing
- **Nidoking:** Moon Stone logo após Nidorino lv16 (stats cedo > moves por nível;
  o moveset final vem de TM/HM).
- **Raichu:** só após Pikachu aprender **Thunderbolt lv26** (senão paga TM24).
- **Eevee:** se for usado, Jolteon (cobre elétrico) ou Vaporeon (cobre água);
  Espeon/Umbreon são impossíveis em FRLG (sem relógio interno p/ friendship-dia/noite
  da forma exigida). Na rota principal Eevee é só shiny hunt/dex.

### 3.3 TMs que valem o dinheiro
- **TM13 Ice Beam (4000 coins ≈ ₽80.000 comprando coins):** o único TM de Game
  Corner que muda lutas (Lapras vs Lance/Giovanni). Alternativa grátis: TM14
  Blizzard (Mansion, 70% acc). Comprar coins só com dinheiro de VS Seeker/Amulet
  Coin/Nuggets; **não** farmar slot machine por input (lento e imprevisível p/
  automação) — comprar coins direto no balcão (50/₽1000, 500/₽10000).
- **TM35 Flamethrower / TM24 Thunderbolt (4000 coins cada):** dispensáveis —
  Charmeleon aprende Flamethrower lv34 e Pikachu Thunderbolt lv26.
- **TM30 Shadow Ball (4500 coins):** luxo p/ Snorlax; Body Slam + Kadabra já
  resolvem Agatha. Só se sobrar dinheiro.
- Grátis e obrigatórios: TM31 Brick Break (S.S. Anne), TM28 Dig (Cerulean,
  temporário), TM29 Psychic (Mr. Psychic, Saffron), TM26 Earthquake (Giovanni),
  TM02 Dragon Claw (Victory Road), TM34 Shock Wave (Surge, p/ Kadabra).

### 3.4 HMs e quem carrega
Cut (reserva/Nidoking temp.) · Fly (Charizard) · Surf (Lapras/Nidoking) ·
Strength (Snorlax) · Flash (reserva) · Rock Smash (Snorlax/reserva) ·
Waterfall (Lapras). Move Deleter em Fuchsia limpa HM temporário no fim.

### 3.5 Master Ball
Guardar para o **primeiro shiny que aparecer entre Mewtwo e Suicune** — é onde ela
compra certeza. Mewtwo não-shiny cai com sono + Ultra Balls; Suicune foge todo
turno, então, se a hunt dele for levada a sério, a Master Ball tende a ser dele e
o Mewtwo se captura na raça. Não gastar em ave lendária.

### 3.6 O que NÃO fazer (tempo/risco)
- Não caçar shiny selvagem aleatório no caminho (1/8192 sem método = custo aberto).
- Não treinar Magikarp do vendedor, fósseis (lv5) nem Eevee p/ o time principal:
  grind sem retorno nesta rota.
- Não entrar na Safari Zone atrás de espécie específica; dex se completa com
  filler barato + evoluções + pesca.
- Não derrotar estático único "sem querer": salvar antes, e se a captura falhar
  por KO, resetar do checkpoint — nunca salvar depois de um KO/fuga de único.

## 4. Estáticos/gifts shiny — lista ordenada e completa

### 4.0 Critério de escopo (explícito)
Entra na lista todo Pokémon **único ou de fonte fixa** cuja geração pode ser
repetida salvando antes da interação: gifts, compras fixas, prêmios, fósseis,
estáticos de overworld, ovo, roaming e lendários de evento. Fica **fora**:
encontros selvagens comuns (hunt aberta, não é "estático"), e **trocas in-game**
(§4.3 — nunca podem ser shiny em FRLG). Classificações:

- **Obrigatório no caminho** = a rota passa por ele e ele é único; se a hunt for
  completa, a pausa/reset acontece ali (voltar depois ou é impossível ou custa caro).
- **Opcional** = desvio ou compra evitável; dá p/ adiar/pular sem travar a rota
  (mas continua único — se pular e salvar depois, perdeu).
- **Escolha excludente** = pegar um impede o outro neste save.
- **Impossível sem evento** = não acessível neste cartucho/ROM GBA sem item de
  distribuição (ver nota Switch no fim da tabela).

Regra de automação p/ todos: **salvar em jogo imediatamente antes da interação
final** (diálogo/confirmação), interagir, conferir shiny (sprite/brilho ou leitura
de memória), se não for shiny e a hunt estiver ativa → reset por input e repetir;
se a hunt não estiver ativa → seguir e **não** salvar de novo até sair da área,
para não consolidar um resultado que ainda se queira refazer.

### 4.1 Tabela ordenada (ordem em que a rota encontra cada um)

| # | Pokémon (lv) | Onde / quando | Classe | Salvar antes de… | Notas |
|---|---|---|---|---|---|
| 0 | Charmander shiny (5) | Lab do Oak | ✅ já obtido | — | É o inicial deste save. Bulbasaur/Squirtle não existem mais neste arquivo. |
| 1 | **Magikarp** (5) | Vendedor, Pokémon Center da Route 4, ₽500 (após Mt. Moon) | Obrigatório no caminho | Confirmar a compra ("So, you'll buy it, am I right?") | Compra única. Não treinar; só hunt/dex. |
| 2 | **Eevee** (25) | Telhado da Celadon Mansion (entrada dos fundos) | Obrigatório no caminho | Pegar a Poké Ball no telhado | Party com espaço. Evoluções só por pedra em FRLG. |
| 3 | **Abra** (9) — 180 coins | Game Corner Prize Corner, Celadon | Opcional (recomendado: vira o Kadabra do time) | Confirmar a troca de coins | Repetível enquanto houver coins — cada compra é uma geração nova; hunt pode continuar depois, mas cada tentativa custa coins. |
| 4 | **Clefairy** (8) — 500 coins | Game Corner | Opcional | Confirmar a troca | Idem. Clefairy também é selvagem no Mt. Moon. |
| 5 | **Dratini** (18) — 2800 coins | Game Corner | Opcional | Confirmar a troca | Dragonite é forte, mas grind lv18→55 não cabe na rota rápida. |
| 6 | **Scyther** (25) — 5500 coins | Game Corner (exclusivo FireRed; LeafGreen tem Pinsir) | Opcional | Confirmar a troca | Também selvagem na Safari Zone (raro). |
| 7 | **Porygon** (26) — 9999 coins | Game Corner | Opcional (caro) | Confirmar a troca | Só existe aqui em FRLG. ≈₽200.000 em coins compradas — deixar p/ pós-game se for caçar. |
| 8 | **Snorlax** (30) | Route 16, com Poké Flute | Obrigatório no caminho | Tocar a Poké Flute / acordar | Um dos dois Snorlax entra no time. Rest + fuga não; ele não foge, mas KO = perdeu. |
| 9 | **Snorlax** (30) | Route 12, com Poké Flute | Obrigatório no caminho | Tocar a Poké Flute / acordar | Segundo e último. Hunt independente do primeiro. |
| 10 | **Electrode** (34) ×2 | Power Plant, disfarçados de item ball | Opcional (desvio c/ Surf) | Interagir com cada item ball falso | Em FRLG são **2 Electrode** (os 6 Voltorb falsos são de Gen I). Selfdestruct: capturar rápido ou resetar; KO perde aquele. |
| 11 | **Zapdos** (50) | Power Plant (fundo) | Opcional (desvio; adiável p/ pré-Elite Four) | Interagir com ele | Único. Não derrotar sem salvar antes. |
| 12 | **Hitmonlee OU Hitmonchan** (25) | Fighting Dojo, Saffron (após o Karate Master) | **Escolha excludente**, no caminho | Escolher qual pegar | Só um por save; o outro só via breeding (Tyrogue, pós-National Dex). Recomendado: Hitmonlee. |
| 13 | **Lapras** (25) | Silph Co. 7F, gift após rival | Obrigatório no caminho | Falar com o funcionário que entrega | Entra no time mesmo se não for shiny. Party com espaço. |
| 14 | **Articuno** (50) | Seafoam Islands B4F | Opcional (no caminho p/ Cinnabar; adiável) | Interagir com ele | Exige Strength nos pedregulhos p/ acalmar a correnteza. |
| 15 | **Omanyte OU Kabuto** (5) | Reviver Helix/Dome Fossil, Pokémon Lab de Cinnabar | **Escolha excludente**, obrigatório no caminho | Entregar o fóssil / receber o Pokémon revivido | A escolha é feita no Mt. Moon; a geração shiny é na revivificação em Cinnabar. Party com espaço; sair e reentrar p/ receber. |
| 16 | **Aerodactyl** (5) | Reviver Old Amber (museu de Pewter, porta dos fundos c/ Cut), Lab de Cinnabar | Obrigatório no caminho | Entregar o Old Amber / receber | Não excludente com o #15 — dá p/ reviver os dois na mesma visita, um reset de cada vez. |
| 17 | **Hypno** (30) | Berry Forest, Three Island (evento Lostelle) | Obrigatório no caminho (Sevii 1–3) | Falar com a Lostelle no fundo da floresta | Estático de script; gênero/ability fixos, shiny variável. Capturar ou derrotar p/ resgatar. |
| 18 | **Moltres** (50) | Mt. Ember, One Island (topo) | Obrigatório no caminho (Sevii 1–3) | Interagir com ele | Único; exige Surf + subida do Mt. Ember. |
| 19 | **Togepi** (ovo → lv5) | Water Labyrinth, Five Island (pós-game) | Opcional (pós-game) | Falar com o senhor na ilhota | **Existe em FRLG.** Exige líder da party com friendship máxima + espaço. Shininess é do ovo/Pokémon gerado na entrega; conferir ao chocar (reset volta p/ antes da entrega). |
| 20 | **Suicune** (50, roaming) | Kanto, após entregar Sapphire ao Celio | Obrigatório no caminho (pós-game) | **Antes de entregar a Sapphire** (§2, passo 40) | Inicial Charmander ⇒ Suicune. Geração no ato da entrega. Sem Roar (bug não afeta). IVs com bug do roamer. |
| 21 | **Mewtwo** (70) | Cerulean Cave (pós Network Machine) | Obrigatório no caminho (pós-game) | Interagir com ele | Fim da rota principal. Master Ball: §3.5. |
| 22 | **Lugia** (70) | Navel Rock | **Impossível sem evento** (GBA) | Interagir com ele | Exige MysticTicket (distribuição Nintendo/Wonder Spot). Sem ticket neste save, não há acesso legítimo. |
| 23 | **Ho-Oh** (70) | Navel Rock (topo) | **Impossível sem evento** (GBA) | Interagir / subir ao topo | Idem MysticTicket. |
| 24 | **Deoxys** (30, Attack Forme no FireRed) | Birth Island | **Impossível sem evento** (GBA) | Puzzle do triângulo / interação final | Exige AuroraTicket. Forma é travada pela versão. |

> **Nota de versão:** na reedição de Nintendo Switch (2026), AuroraTicket e
> MysticTicket são entregues automaticamente após a Elite Four, e #22–24 viram
> opcionais pós-game. **Este save é de ROM GBA USA**, onde isso não acontece —
> por isso estão classificados como impossíveis sem evento. Se um dia o save for
> migrado, reclassificar.

### 4.2 Resumo de contagem
24 alvos pós-inicial: 11 obrigatórios no caminho (incl. os 2 Snorlax e Mewtwo/Suicune),
2 escolhas excludentes (Hitmon, fóssil Mt. Moon), 8 opcionais (5 Game Corner,
2 Electrode contam como 1 linha/2 indivíduos, Zapdos, Articuno, Togepi),
3 impossíveis sem evento. Game Corner é o único grupo repetível (custa coins por
tentativa); todos os outros são chance única por save.

### 4.3 Fora do escopo (não caçar)
- **Trocas in-game** (Jynx, Farfetch'd, Mr. Mime, Lickitung, Tangela, Electrode,
  Seel, Nidoran♀, etc.): Pokémon com OT/nature/IVs fixos — **nunca shiny** em FRLG.
  Fazer só por dex/uso, sem reset.
- **Selvagens comuns e Safari Zone:** hunt aberta 1/8192, sem ponto de save útil.
- **Breeding** (Day Care, Four Island, pós-National Dex): sem Masuda em Gen III,
  também 1/8192 por ovo; só faz sentido como projeto separado pós-zerar.

## 5. Marcos/checkpoints para automação

Cada marco = salvar em jogo + copiar o save de trabalho com o nome do marco +
registrar (mapa, badges, party/níveis, dinheiro) por leitura de memória.
Nunca sobrescrever `original/`. Primeiro marco é o pedido: encomenda + Pokédex.

| Marco | Ponto | Verificação mínima antes de seguir |
|---|---|---|
| C00-inicio | Save atual (lab, Charmander shiny lv5) | Cópia do original guardada; hash registrado fora daqui |
| **C01-encomenda-pokedex** | Parcel entregue, Pokédex + 5 balls | Pokédex na mochila; ₽ p/ balls/potions |
| C02-mankey-pikachu | Mankey (Route 22) + Pikachu (floresta) capturados | Party ≥3; Charmander ≥lv9 (Ember) |
| C03-brock | Boulder Badge | Mankey/Charmander lv13+; Running Shoes |
| C04-nidoran-mtmom | Nidoran♂ + Moon Stone + fóssil escolhido | Fóssil na mochila (anotar Helix/Dome) |
| C05-magikarp | Magikarp do vendedor resolvido (shiny ou aceito) | ₽500 gastos; não salvar por cima se hunt ativa |
| C06-misty | Cascade Badge + S.S. Ticket | Pikachu lv20+; Charmeleon |
| C07-cut-surge | HM01 Cut + Thunder Badge | Flash pego (10 espécies); Pikachu <lv26 ou já com Thunderbolt |
| C08-celadon-estaticos | Eevee + Game Corner resolvidos | Coin Case; Abra do time obtido |
| C09-flute-erika | Poké Flute + Rainbow Badge + Fly | Silph Scope usado; Mr. Fuji resgatado |
| C10-snorlax-x2 | Os dois Snorlax resolvidos | 1 Snorlax no time; Super Rod |
| C11-koga-surf-strength | Soul Badge + HM03/HM04 | Lapras ainda não; Safari feito |
| C12-powerplant | Electrode ×2 + Zapdos resolvidos (ou adiados c/ save prévio) | TM25/TM17 pegos |
| C13-silph-lapras | Hitmon escolhido + Lapras + Master Ball | Lapras no time; Master Ball intacta |
| C14-sabrina | Marsh Badge | Núcleo lv40+ |
| C15-articuno-fosseis | Articuno + fósseis revividos (ou adiados) | Old Amber já entregue/resolvido |
| C16-blaine-sevii123 | Volcano Badge + Moltres + Hypno + HM06 | Tri-Pass; Rock Smash |
| C17-giovanni | Earth Badge + TM26 | Time lv47–50 |
| C18-pre-elitefour | Indigo Plateau, itens estocados | Núcleo 55–58; Full Restore/Revive |
| C19-campeao | Hall of Fame | Créditos; volta a Pallet |
| C20-nationaldex | 60 capturadas + National Dex | Contador de capturadas ≥60 |
| C21-ruby-rainbowpass | Ruby entregue, Rainbow Pass | Ilhas 4–7 abertas; HM07 Waterfall |
| C22-togepi | Ovo de Togepi resolvido | Friendship do líder máxima antes |
| **C23-pre-sapphire** | **Antes de entregar a Sapphire ao Celio** | **Checkpoint sagrado do Suicune — nunca sobrescrever até o roamer ser resolvido** |
| C24-mewtwo | Mewtwo resolvido | Cerulean Cave aberta |
| C25-suicune | Suicune capturado | Fim da rota; rematch da liga é opcional |

Regras de checkpoint:
1. Checkpoint novo só depois de curar e salvar em jogo; nome = marco + data.
2. Antes de qualquer estático da §4, o checkpoint vigente tem que ser o de
   **antes** da interação — se a automação salvar depois de um resultado ruim,
   voltar ao checkpoint anterior, nunca "aceitar e seguir" por acidente.
3. C23 só é aposentado depois que o Suicune for encontrado e conferido.
4. Falha de captura em único (KO/fuga/Selfdestruct) = reset do checkpoint,
   não improviso.

## 6. Fontes

Save: leitura direta do arquivo (seção 0). Fatos externos conferidos em:

- Walkthrough/ordem geral e ginásios: https://game8.co/games/Pokemon-FireRed-LeafGreen/archives/582181 · https://www.serebii.net/fireredleafgreen/gyms.shtml · https://bulbapedia.bulbagarden.net/wiki/FireRed_Version
- Elite Four/campeão: https://www.serebii.net/fireredleafgreen/elitefour.shtml
- Estáticos/gifts e pontos de geração: https://retailrng.com/frlg/beginner/frlgstatic/ · https://game8.co/games/Pokemon-FireRed-LeafGreen/archives/583259 · https://www.serebii.net/fireredleafgreen/gift.shtml · https://www.serebii.net/fireredleafgreen/interactable.shtml
- Charmander/Metal Claw e Brock: https://pokemondb.net/pokedex/charmander/moves/3 · https://www.smogon.com/articles/brock-starter-stomp
- Encontros iniciais (Mankey Route 22, Pikachu 5%, Nidoran Route 3): https://www.pokemon-france.com/en/jeux-video/firered-leafgreen-which-pokemon-to-catch-before-brock-route-1-to-viridian-forest/ · https://dexvoyage.com/nuzlocke/firered-leafgreen/areas-1/
- Game Corner (prêmios/coins/TMs): https://bulbapedia.bulbagarden.net/wiki/Celadon_Game_Corner · https://pokemondb.net/firered-leafgreen/tms
- HMs: https://www.dexerto.com/wikis/pokemon-firered-leafgreen/all-hm-locations-uses/
- Power Plant (2 Electrode falsos, Zapdos): https://rankedboost.com/pokemon/location/firered-leafgreen/power-plant/ · https://dexvoyage.com/walkthrough/firered-leafgreen/15-power-plant-sea-routes-seafoam-islands/
- Hypno da Berry Forest: https://rankedboost.com/pokemon/location/firered-leafgreen/berry-forest/
- Togepi (Water Labyrinth, friendship máxima): https://bulbapedia.bulbagarden.net/wiki/Appendix:FireRed_and_LeafGreen_walkthrough/Section_19 · https://bulbapedia.bulbagarden.net/wiki/List_of_in-game_event_Pok%c3%a9mon_(FireRed_and_LeafGreen)
- Pós-game/National Dex/Ruby/Sapphire/Mewtwo: https://game8.co/games/pokemon-firered-leafgreen/archives/583263 · https://pokemondungeon.com/pokemon-firered-and-leafgreen/
- Roaming beast (Suicune p/ Charmander, geração na entrega da Sapphire, bugs): https://bulbapedia.bulbagarden.net/wiki/Roam · https://www.serebii.net/fireredleafgreen/legendary.shtml · https://gamerant.com/firered-leafgreen-all-legendary-pokemon-locations-frlg
- Eventos Lugia/Ho-Oh/Deoxys (tickets GBA vs Switch): https://serebii.net/red_green/tickets.shtml · https://www.serebii.net/fireredleafgreen/legendary.shtml
- Trocas in-game nunca shiny: https://bulbapedia.bulbagarden.net/wiki/List_of_in-game_trade_Pok%C3%A9mon_in_Pok%C3%A9mon_FireRed_and_LeafGreen
