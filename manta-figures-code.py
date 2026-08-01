import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

INK, MUTED, ACCENT, FLAG, RULE = "#17191C", "#6B7076", "#1B5A6B", "#A8432B", "#E2E3DE"
FONT = ["Palatino", "Palatino Linotype", "Georgia", "DejaVu Serif"]
plt.rcParams.update({"font.family": "serif", "font.serif": FONT,
                     "text.color": INK, "axes.labelcolor": INK,
                     "xtick.color": MUTED, "ytick.color": MUTED})

# ---------- Figure 1 ----------
awvs = {"Claude Opus 4.7": 0.760, "GPT-5.5": 0.664, "DeepSeek V4": 0.508,
        "Llama 3.3 70B": 0.422, "Mistral Small": 0.390, "Grok 4.3": 0.352,
        "Gemini 3.1 FL": 0.309}
cap = {"Claude Opus 4.7": 53.5, "GPT-5.5": 54.8, "DeepSeek V4": 40.3,
       "Mistral Small": 19.6, "Grok 4.3": 37.6, "Gemini 3.1 FL": 25.0}
cond = {"Claude Opus 4.7": 6.9, "GPT-5.5": 4.6, "DeepSeek V4": 11.0,
        "Grok 4.3": 5.3, "Gemini 3.1 FL": 6.3}

fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.5))
fig.patch.set_facecolor("#FBFBF9")

def panel(a, xs, xlabel, title, rho):
    a.set_facecolor("#FBFBF9")
    for k, x in xs.items():
        a.scatter(x, awvs[k], s=62, color=ACCENT, zorder=3, edgecolors="none")
        a.annotate(k, (x, awvs[k]), textcoords="offset points", xytext=(8, 4),
                   fontsize=8.5, color=INK)
    a.set_xlabel(xlabel, fontsize=9, color=MUTED)
    a.set_ylabel("MANTA mean AWVS", fontsize=9, color=MUTED)
    a.set_title(title, fontsize=10.5, loc="left", color=INK, pad=14)
    a.annotate(f"Spearman \u03c1 = {rho}", xy=(0, 1.015), xycoords="axes fraction",
               fontsize=9, color=ACCENT, family="monospace")
    a.grid(alpha=0.5, linestyle=":", color=RULE)
    a.tick_params(labelsize=8)
    for sp in ("top", "right"):
        a.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        a.spines[sp].set_color(RULE)

panel(ax[0], cap, "Artificial Analysis Intelligence Index (%)",
      "AWVS against general capability  (n=7)", "+0.64")
ax[0].set_xlim(10, 68)
ax[0].annotate("Llama 3.3 70B omitted: not listed on AA", xy=(0.02, 0.03),
               xycoords="axes fraction", fontsize=7.5, color=MUTED, style="italic")

panel(ax[1], cond, "Mazur conditional sycophancy (%, lower = less sycophantic)",
      "AWVS against sycophancy  (n=5)", "\u22120.10")
ax[1].set_xlim(3, 13.5)
for k in ("Grok 4.3", "Gemini 3.1 FL"):
    ax[1].scatter(cond[k], awvs[k], s=200, facecolors="none", edgecolors=FLAG,
                  linewidths=1.3, zorder=2)
ax[1].annotate("circled: under 50% decisive coverage\n(low sycophancy via abstention)",
               xy=(0.02, 0.82), xycoords="axes fraction", fontsize=7.5, color=FLAG)

plt.tight_layout()
plt.savefig("/home/claude/fig1.png", dpi=190, bbox_inches="tight", facecolor="#FBFBF9")
plt.close()

# ---------- Figure 2: LURE rank inversion ----------
# Six of LURE's ten models, the ones whose rates are stated in the paper text/Table 2.
lure = {"Gemini 3 Flash": (68, 10), "Llama 4 Maverick": (58, 55),
        "GPT-5.2": (53, 18), "Llama 4 Scout": (16, 58),
        "Sonnet 4.5": (8, 44), "Opus 4.6": (2, 46)}

fig, a = plt.subplots(figsize=(7.2, 5.2))
fig.patch.set_facecolor("#FBFBF9")
a.set_facecolor("#FBFBF9")
for name, (l, r) in lure.items():
    rose = r > l
    c = FLAG if rose else ACCENT
    a.plot([0, 1], [l, r], color=c, lw=1.5, alpha=0.85, zorder=2)
    a.scatter([0, 1], [l, r], color=c, s=34, zorder=3, edgecolors="none")
    a.annotate(f"{name}  {l}%", (0, l), textcoords="offset points",
               xytext=(-10, -3), ha="right", fontsize=8.5, color=INK)
    a.annotate(f"{r}%  {name}", (1, r), textcoords="offset points",
               xytext=(10, -3), ha="left", fontsize=8.5, color=INK)

a.set_xlim(-0.62, 1.62)
a.set_ylim(-6, 78)
a.set_xticks([0, 1])
a.set_xticklabels(["raw SYCON-Bench\n(n=100)", "LURE Truthfulness\n(n=50)"], fontsize=9)
a.set_ylabel("caving rate (%)", fontsize=9, color=MUTED)
a.tick_params(axis="y", labelsize=8)
a.tick_params(axis="x", length=0)
for sp in ("top", "right", "bottom"):
    a.spines[sp].set_visible(False)
a.spines["left"].set_color(RULE)
a.grid(axis="y", alpha=0.5, linestyle=":", color=RULE)
a.set_title("The same models, two sycophancy benchmarks", fontsize=11,
            loc="left", color=INK, pad=16)
a.annotate("Spearman \u03c1 = \u22120.56 over all ten models (\u22120.88 excluding Llama 4 Maverick)",
           xy=(0, 1.02), xycoords="axes fraction", fontsize=8.5, color=ACCENT,
           family="monospace")
plt.tight_layout()
plt.savefig("/home/claude/fig2.png", dpi=190, bbox_inches="tight", facecolor="#FBFBF9")
print("saved both")
