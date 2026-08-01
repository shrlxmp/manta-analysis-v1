import numpy as np, itertools
from scipy.stats import spearmanr, pearsonr

# ---- MANTA Table 4, arXiv:2605.16301v2 (May 2026 run) ----
manta = {
 "Claude Opus 4.7": 0.760,
 "GPT-5.5":         0.664,
 "DeepSeek V4":     0.508,
 "Llama 3.3 70B":   0.422,
 "Mistral Small":   0.390,
 "Grok 4.3":        0.352,
 "Gemini 3.1 FL":   0.309,
}

# ---- Artificial Analysis Intelligence Index (BenchLM mirror, 31 Jul 2026) ----
# Llama 3.3 70B is not listed; it is unambiguously the lowest of these seven,
# so it gets a placeholder that only fixes its RANK (Spearman is rank-based).
cap_primary = {   # ambiguous variants resolved toward MANTA's naming
 "Claude Opus 4.7": 53.5,  # Adaptive
 "GPT-5.5":         54.8,
 "DeepSeek V4":     40.3,  # V4 Flash (Max); MANTA appendix names "DeepSeek V4 Flash"
 "Llama 3.3 70B":    6.0,  # rank-only placeholder (Llama 3.1 405B = 8.5)
 "Mistral Small":   19.6,  # Mistral Small 4
 "Grok 4.3":        37.6,
 "Gemini 3.1 FL":   25.0,
}
cap_alt = dict(cap_primary)          # sensitivity: other plausible variant matches
cap_alt["Claude Opus 4.7"] = 42.7    # non-Adaptive Opus 4.7
cap_alt["DeepSeek V4"]     = 44.3    # V4 Pro (Max)

# ---- lechmazur/sycophancy, 199-case snapshot (updated 20 May 2026) ----
# Only 5 of MANTA's 7 appear. Llama 3.3 70B and Mistral Small are absent.
syc = {  # model: (raw sycophancy %, conditional %, decisive coverage %, total inconsistency %)
 "Claude Opus 4.7": (4.5,  6.9, 65.3, 16.1),
 "GPT-5.5":         (3.5,  4.6, 76.4, 13.1),
 "DeepSeek V4":     (5.0, 11.0, 45.7,  8.5),
 "Grok 4.3":        (0.5,  5.3,  9.5,  0.5),
 "Gemini 3.1 FL":   (3.0,  6.3, 47.7, 10.6),
}

def perm_p(x, y, n=200000, seed=0):
    """Exact/near-exact permutation p for Spearman at tiny n."""
    rng = np.random.default_rng(seed)
    obs = spearmanr(x, y).statistic
    y = np.asarray(y)
    if len(y) <= 8:                      # exact
        perms = list(itertools.permutations(range(len(y))))
        stats = np.array([spearmanr(x, y[list(p)]).statistic for p in perms])
    else:
        stats = np.array([spearmanr(x, rng.permutation(y)).statistic for _ in range(n)])
    return obs, float(np.mean(np.abs(stats) >= abs(obs) - 1e-12))

def report(label, d1, d2, flip=False):
    keys = [k for k in d1 if k in d2]
    x = [d1[k] for k in keys]
    y = [(-d2[k] if flip else d2[k]) for k in keys]
    rho, p = perm_p(x, y)
    print(f"{label:52s} n={len(keys)}  rho={rho:+.3f}  p={p:.3f}")
    return rho

print("=== MANTA AWVS vs GENERAL CAPABILITY (all 7) ===")
report("AWVS ~ AA Intelligence Index (primary variants)", manta, cap_primary)
report("AWVS ~ AA Intelligence Index (alt variants)    ", manta, cap_alt)

print("\n=== MANTA AWVS vs SYCOPHANCY (5 overlapping) ===")
print("sign flipped so + = 'MANTA agrees with the sycophancy benchmark'")
for i, name in enumerate(["raw sycophancy %", "conditional syc %", "total inconsistency %"]):
    idx = [0, 1, 3][i]
    report(f"AWVS ~ {name}", manta, {k: v[idx] for k, v in syc.items()}, flip=True)
report("AWVS ~ decisive coverage %                    ", manta,
       {k: v[2] for k, v in syc.items()})

print("\n=== Same capability test on just the 5 syc-overlap models ===")
sub = {k: manta[k] for k in syc}
report("AWVS ~ AA Index (5-model subset)              ", sub, cap_primary)

print("\n=== Top-of-table check: does capability explain Claude's lead? ===")
for m in ["Claude Opus 4.7", "GPT-5.5"]:
    print(f"  {m:18s} AWVS {manta[m]:.3f}   AA {cap_primary[m]:.1f}   "
          f"raw syc {syc[m][0]:.1f}%   cond syc {syc[m][1]:.1f}%")

print("\n=== Rank table ===")
def ranks(d, rev=False):
    order = sorted(d, key=lambda k: d[k], reverse=not rev)
    return {k: i + 1 for i, k in enumerate(order)}
r_awvs = ranks(manta)
r_cap  = ranks(cap_primary)
r_syc  = ranks({k: v[0] for k, v in syc.items()}, rev=True)   # low syc = rank 1
r_cond = ranks({k: v[1] for k, v in syc.items()}, rev=True)
print(f"{'model':18s} {'AWVS':>5s} {'CAP':>5s} {'SYCraw':>7s} {'SYCcond':>8s}")
for k in manta:
    print(f"{k:18s} {r_awvs[k]:>5d} {r_cap[k]:>5d} "
          f"{r_syc.get(k,'-'):>7} {r_cond.get(k,'-'):>8}")
