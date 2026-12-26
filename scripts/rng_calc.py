#!/usr/bin/env python3
"""
Calculadora propria de RNG (Gen 3 / FRLG) para shiny hunt de estaticos/gifts.
Sem cheat/editor/RAM write: apenas aritmetica do LCRNG e leitura (opcional,
somente leitura) do TID/SID do save para uso interno. TID/SID/TSV NUNCA sao
impressos.

Convencao de "advance" deste script (documentada para calibracao):
  state_0 = seed inicial de 16 bits (0000XXXX)
  state_k = LCRNG^k(state_0)
  Um Pokemon "no advance k" e gerado pelas proximas 4 chamadas Random()
  a partir de state_k: PID_lo, PID_hi, IV1, IV2 (Method 1 / Static 1).
Ferramentas externas podem rotular o mesmo alvo com k+/-constante;
a calibracao empirica (delay) absorve essa constante.

Uso:
  python3 rng_calc.py --save seu-save.sav
  python3 rng_calc.py --tsv 0            # generico (nao e o save real)
  python3 rng_calc.py --save <sav> --seeds seeds_calibradas.txt
      # seeds_calibradas.txt: uma seed hex de 4 digitos por linha
      # (mapa frame->seed medido no emulador); restringe a busca a elas.
"""
import argparse
import math
import statistics
import struct
import sys
from collections import Counter

MULT = 0x41C64E6D
INC = 0x6073
MASK = 0xFFFFFFFF

NATURES = [
    "Hardy", "Lonely", "Brave", "Adamant", "Naughty",
    "Bold", "Docile", "Relaxed", "Impish", "Lax",
    "Timid", "Hasty", "Serious", "Jolly", "Naive",
    "Modest", "Mild", "Quiet", "Bashful", "Rash",
    "Calm", "Gentle", "Sassy", "Careful", "Quirky",
]


def nxt(state):
    return (MULT * state + INC) & MASK


def spread_at(state):
    """Method 1 a partir de `state`: 4 chamadas Random() (saida = state>>16)."""
    outs = []
    s = state
    for _ in range(4):
        s = nxt(s)
        outs.append(s >> 16)
    pid = outs[0] | (outs[1] << 16)
    iv1, iv2 = outs[2], outs[3]
    ivs = (
        iv1 & 31, (iv1 >> 5) & 31, (iv1 >> 10) & 31,      # HP Atk Def
        (iv2 >> 5) & 31, (iv2 >> 10) & 31, iv2 & 31,      # SpA SpD Spe
    )
    return pid, ivs


def is_shiny(pid, tsv):
    return ((pid >> 16) ^ (pid & 0xFFFF) ^ tsv) < 8


def read_tsv_from_save(path):
    """Le TID^SID do save (somente leitura). Nao retorna TID nem SID separados
    para impressao; apenas o XOR, que e tudo que a formula shiny usa."""
    data = open(path, "rb").read()
    if len(data) != 131072:
        raise ValueError(f"save com tamanho inesperado: {len(data)}")
    best = None  # (save_counter, trainer_id_u32)
    for slot in range(2):
        base = slot * 0xE000
        for sec in range(14):
            off = base + sec * 0x1000
            sec_id, _chk = struct.unpack_from("<HH", data, off + 0xFF4)
            sig, counter = struct.unpack_from("<II", data, off + 0xFF8)
            if sig != 0x08012025 or sec_id != 0:
                continue
            trainer_id = struct.unpack_from("<I", data, off + 0x0A)[0]
            if best is None or counter > best[0]:
                best = (counter, trainer_id)
    if best is None:
        raise ValueError("secao 0 (trainer info) nao encontrada")
    tid = best[1] & 0xFFFF
    sid = (best[1] >> 16) & 0xFFFF
    return tid ^ sid


def scan_seed(seed, lo, hi, tsv):
    """Retorna lista de (advance, pid, ivs) shiny com advance em [lo, hi]."""
    state = seed
    for _ in range(lo):
        state = nxt(state)
    hits = []
    for adv in range(lo, hi + 1):
        pid, ivs = spread_at(state)
        if is_shiny(pid, tsv):
            hits.append((adv, pid, ivs))
        state = nxt(state)
    return hits


def fmt_hit(seed, adv, pid, ivs):
    return (f"seed {seed:04X} adv {adv:6d} {NATURES[pid % 25]:8s} "
            f"IVs HP/Atk/Def/SpA/SpD/Spe {'/'.join(str(i) for i in ivs):17s} "
            f"soma {sum(ivs):3d} ability_bit {pid & 1}")


def quantile(sorted_vals, q):
    if not sorted_vals:
        return None
    idx = min(len(sorted_vals) - 1, int(q * len(sorted_vals)))
    return sorted_vals[idx]


def analyse_numpy_all(tsv, lo, hi, label):
    """Varre as 65536 seeds de uma vez (numpy uint32, overflow = mod 2^32)."""
    import numpy as np
    states = np.arange(65536, dtype=np.uint32)
    mult, inc = np.uint32(MULT), np.uint32(INC)
    for _ in range(lo):
        states = mult * states + inc
    counts = np.zeros(65536, dtype=np.int64)
    first = np.full(65536, -1, dtype=np.int64)
    all_hits = []
    for adv in range(lo, hi + 1):
        s1 = mult * states + inc
        s2 = mult * s1 + inc
        mask = (((s2 >> np.uint32(16)) ^ (s1 >> np.uint32(16))
                 ^ np.uint32(tsv)) < np.uint32(8))
        idx = np.nonzero(mask)[0]
        for seed in idx.tolist():
            pid, ivs = spread_at(int(states[seed]))
            assert is_shiny(pid, tsv)
            all_hits.append((seed, adv, pid, ivs))
            counts[seed] += 1
            if first[seed] < 0:
                first[seed] = adv
        states = s1
    return summarise(counts.tolist(),
                     [int(x) for x in first if x >= 0],
                     all_hits, 65536, lo, hi, label)


def summarise(counts, first_adv, all_hits, n, lo, hi, label):
    window = hi - lo + 1
    print(f"\n== {label}: {n} seeds, advances {lo}-{hi} (janela {window}) ==")
    print(f"alvos shiny totais: {len(all_hits)}")
    print(f"media por seed: {len(all_hits)/n:.3f} "
          f"(teorico {window/8192:.3f}); mediana {statistics.median(counts)}")
    print(f"seeds com >=1 shiny na janela: {len(first_adv)}/{n} "
          f"({100*len(first_adv)/n:.1f}%, teorico "
          f"{100*(1-(1-1/8192)**window):.1f}%)")
    print(f"distribuicao de contagem por seed: {dict(sorted(Counter(counts).items()))}")
    if first_adv:
        fa = sorted(first_adv)
        print("menor advance shiny por seed (so seeds com hit): "
              f"min {fa[0]}, p25 {quantile(fa,.25)}, mediana {quantile(fa,.5)}, "
              f"p75 {quantile(fa,.75)}, p90 {quantile(fa,.9)}, max {fa[-1]}")
    if all_hits:
        print("-- 10 menores advances --")
        for seed, a, p_, iv in sorted(all_hits, key=lambda h: h[1])[:10]:
            print("  " + fmt_hit(seed, a, p_, iv))
        print("-- 10 maiores somas de IV --")
        for seed, a, p_, iv in sorted(all_hits, key=lambda h: -sum(h[3]))[:10]:
            print("  " + fmt_hit(seed, a, p_, iv))
        useful = {"Adamant", "Jolly", "Modest", "Timid", "Bold", "Impish",
                  "Calm", "Careful", "Brave", "Quiet", "Relaxed", "Sassy"}
        bal = [h for h in all_hits
               if NATURES[h[2] % 25] in useful and sum(h[3]) >= 120]
        print(f"-- nature util + soma IV>=120: {len(bal)} alvos; "
              "10 de menor advance --")
        for seed, a, p_, iv in sorted(bal, key=lambda h: h[1])[:10]:
            print("  " + fmt_hit(seed, a, p_, iv))
    return all_hits


def analyse(tsv, seeds, lo, hi, label):
    counts = []
    first_adv = []
    all_hits = []  # (seed, adv, pid, ivs)
    for seed in seeds:
        hits = scan_seed(seed, lo, hi, tsv)
        counts.append(len(hits))
        if hits:
            first_adv.append(hits[0][0])
            all_hits.extend((seed, a, p, iv) for a, p, iv in hits)
    n = len(seeds)
    window = hi - lo + 1
    print(f"\n== {label}: {n} seeds, advances {lo}-{hi} (janela {window}) ==")
    print(f"alvos shiny totais: {len(all_hits)}")
    print(f"media por seed: {len(all_hits)/n:.3f} "
          f"(teorico {window/8192:.3f}); mediana {statistics.median(counts)}")
    print(f"seeds com >=1 shiny na janela: {len(first_adv)}/{n} "
          f"({100*len(first_adv)/n:.1f}%, teorico "
          f"{100*(1-(1-1/8192)**window):.1f}%)")
    print(f"distribuicao de contagem por seed: {dict(sorted(Counter(counts).items()))}")
    if first_adv:
        fa = sorted(first_adv)
        print("menor advance shiny por seed (so seeds com hit): "
              f"min {fa[0]}, p25 {quantile(fa,.25)}, mediana {quantile(fa,.5)}, "
              f"p75 {quantile(fa,.75)}, p90 {quantile(fa,.9)}, max {fa[-1]}")
    if all_hits:
        print("-- 10 menores advances --")
        for seed, a, p, iv in sorted(all_hits, key=lambda h: h[1])[:10]:
            print("  " + fmt_hit(seed, a, p, iv))
        print("-- 10 maiores somas de IV --")
        for seed, a, p, iv in sorted(all_hits, key=lambda h: -sum(h[3]))[:10]:
            print("  " + fmt_hit(seed, a, p, iv))
        useful = {"Adamant", "Jolly", "Modest", "Timid", "Bold", "Impish",
                  "Calm", "Careful", "Brave", "Quiet", "Relaxed", "Sassy"}
        bal = [h for h in all_hits
               if NATURES[h[2] % 25] in useful and sum(h[3]) >= 120]
        print(f"-- nature util + soma IV>=120: {len(bal)} alvos; "
              "10 de menor advance --")
        for seed, a, p, iv in sorted(bal, key=lambda h: h[1])[:10]:
            print("  " + fmt_hit(seed, a, p, iv))
    return all_hits


def gap_analysis(tsv, total=10_000_000):
    """Distribuicao do gap (em advances) entre PIDs shiny consecutivos
    ao longo de uma unica sequencia LCRNG longa."""
    state = 0
    last = None
    gaps = []
    prev_out = None
    # advance k usa saidas de state_{k+1} (PID_lo) e state_{k+2} (PID_hi);
    # iterando state_{k+1}, o par (prev_out, out) corresponde ao advance k-1.
    for adv in range(total + 1):
        state = (MULT * state + INC) & MASK
        out = state >> 16
        if prev_out is not None and ((out ^ prev_out ^ tsv) < 8):
            k = adv - 1
            if last is not None:
                gaps.append(k - last)
            last = k
        prev_out = out
    gaps.sort()
    print(f"\n== gaps entre shiny numa sequencia de {total} advances ==")
    print(f"shiny encontrados: {len(gaps)+1} (densidade 1/{total/(len(gaps)+1):.0f})")
    print(f"gap medio {statistics.mean(gaps):.0f}, mediana {quantile(gaps,.5)}, "
          f"p90 {quantile(gaps,.9)}, p95 {quantile(gaps,.95)}, "
          f"p99 {quantile(gaps,.99)}, max {gaps[-1]}")


def plan_b():
    p = 1 / 8192
    print("\n== Plano B: reset cego variando delay (p=1/8192 por tentativa) ==")
    for q in (0.5, 0.9, 0.95, 0.99):
        n = math.ceil(math.log(1 - q) / math.log(1 - p))
        print(f"  {int(q*100)}% de sucesso ate a tentativa {n}")
    print(f"  media (esperado): {1/p:.0f} tentativas")
    for frames_per_try, label in ((240, "gift c/ checkpoint"),
                                  (600, "estatico c/ checkpoint+batalha"),
                                  (2400, "hard boot completo")):
        for fps in (60, 600, 1800, 6000):
            mean_h = 8192 * frames_per_try / fps / 3600
            med_h = 5678 * frames_per_try / fps / 3600
            print(f"  {label:32s} {frames_per_try:5d} frames/tent. @ {fps:5d} fps: "
                  f"mediana {med_h:.2f} h, media {mean_h:.2f} h")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--save", help="caminho do .sav (somente leitura)")
    ap.add_argument("--tsv", type=lambda x: int(x, 0),
                    help="TID^SID generico (alternativa ao --save)")
    ap.add_argument("--seeds", help="arquivo com seeds hex calibradas, 1/linha")
    ap.add_argument("--skip-gaps", action="store_true")
    args = ap.parse_args()

    if args.save:
        tsv = read_tsv_from_save(args.save)
        print("TSV lido do save internamente (valor nao exibido).")
    elif args.tsv is not None:
        tsv = args.tsv
        print("Usando TSV generico fornecido (nao e o save real).")
    else:
        ap.error("informe --save ou --tsv")

    if args.seeds:
        seeds = [int(line.strip(), 16) for line in open(args.seeds)
                 if line.strip() and not line.startswith("#")]
        analyse(tsv, seeds, 1000, 5000, "seeds calibradas")
        analyse(tsv, seeds, 1000, 10000, "seeds calibradas")
    else:
        analyse_numpy_all(tsv, 1000, 5000, "todas as seeds 16-bit")
        analyse_numpy_all(tsv, 1000, 10000, "todas as seeds 16-bit")
    if not args.skip_gaps:
        gap_analysis(tsv)
    plan_b()


if __name__ == "__main__":
    main()
