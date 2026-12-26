# Resultados completos — run de origem / Full results — origin run

Rota, método e pacote por **Peffv**.

Checkpoint final: `2026-12-25_C51-ditto-shiny.sav`
sha256 `4939488d32282dddc0e8164e28356bbbfabcb46234cbd8d3fce1a33c2ded15ce`

## Estáticos/gifts shiny / Static & gift shinies

| Pokémon | Observação / Note |
|---|---|
| Charmander (inicial/starter) | shiny nv5 no save de partida |
| Magikarp | vendedor Route 4, calibração + 1 tentativa mirando |
| Eevee | gift Celadon Mansion; **sem evoluir**, decisão do dono |
| Snorlax ×2 | Route 16 e Route 12, mesmo save (com rollback honesto) |
| Hitmonlee | Fighting Dojo (Hitmonchan só por troca) |
| Lapras | Silph Co. |
| Omanyte | fóssil Helix (Kabuto só por troca), Brave |
| Aerodactyl | Old Amber, Rash; aprendeu Fly depois |

## Lendários / Legendaries

| Pokémon | Bola / Ball | Detalhe |
|---|---|---|
| Zapdos shiny nv50 | Poké Ball normal | Naughty, HP17/Atk10/Def16/Spe22/SpA14/SpD19 |
| Articuno shiny nv50 | Poké Ball normal | idem |
| Moltres shiny nv50 | Poké Ball normal | idem |
| Mewtwo shiny nv70 | **Master Ball** | **Timid, IV total 171** HP31/Atk21/Def29/SpA31/SpD30/Spe29; seed de boot 0xCEBB (~47 mil probes) + diálogo; sem RAM write |
| Suicune shiny nv50 | **Poké Ball normal** | Bold HP28/Atk4/Def27/SpA31/SpD8/Spe1; Wobbuffet nv61 Shadow Tag, Route 11 |

## Extras

- **Fita de Campeão** no Mewtwo shiny (revanche da Liga, vivo nv72,
  Hall of Fame gravado, ribbons 0x8000 em todo o time).
- **Dragonite shiny nv55** — Dratini shiny nv25 Careful
  (HP30/Atk7/Def0/Spe21/SpA10/SpD27) da Safari Zone, 1ª Safari Ball,
  após corrigir bug que descartava capturas na tela de apelido
  (308 encontros shiny registrados antes do diagnóstico).
- **Ditto shiny nv23 Naive** (HP14/Atk10/Def10/Spe8/SpA24/SpD0),
  Route 14, Sweet Scent em frame shiny, 9 Poké Balls normais.
- **Selvagens shiny Route 14** no mesmo save: Pidgeotto nv29 Jolly
  (HP25/Atk22/Def24/Spe29/SpA1/SpD15), Oddish nv24 Modest
  (HP2/Atk12/Def9/Spe8/SpA11/SpD29), Venonat nv26 Timid
  (HP15/Atk13/Def12/Spe20/SpA6/SpD4).
- Pokédex: 61 espécies, National Dex liberada.
- Time final: Lapras/Snorlax/Charizard/Mewtwo/Articuno/Eevee, todos shiny.

## Exceção Rare Candy (declarada) / Rare Candy exception (declared)

×900 adicionado pelo dono via editor. Usos: 48 até a Liga; 118
consumidos no filler de dex (+1 entregue segurado ao Snorlax, bolsa a
733); 33 vendidos (financiar balls do Suicune); 32 no Golbat nv54
Mean Look; 30 consumidos na evolução Dratini→Dragonite (+1 entregue
segurado ao Mewtwo). **Restam 639 no C51: 637 na bolsa + 2 segurados
(Snorlax e Mewtwo)**, conferido por scan do save. Run não é 100% sem
modificação; nenhum Pokémon foi gerado/editado.

## Método / Method

Emulador acelerado + inputs + timing/RNG manipulation; memória
somente leitura. Escrever seed na memória é outro método — passa em
verificador, mas não é este e não deve ser apresentado como tal.
