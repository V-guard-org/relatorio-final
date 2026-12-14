"""Eventos recebidos pelo servidor por sessão (Tabela tab:sessoes do relatório).
Números: dados-ensaios 8e88422 (até 07/12) e a tabela do relatório (11 e 12/12)."""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sessoes = [  # rótulo, distração, fadiga
    ("10–11/11\nOBD-II simulado", 8, 3),
    ("11/11 (1)\nOBD-II simulado", 33, 0),
    ("11/11 (2)\nOBD-II simulado", 21, 0),
    ("27/11\nCarro, motor desligado", 9, 0),
    ("07/12\nCarro em movimento", 31, 4),
    ("11/12\nCarro, OBD-II simulado", 129, 5),
    ("12/12\nCarro, OBD-II simulado", 53, 18),
]
AZUL, LARANJA, CINZA = "#257DE0", "#F47230", "#666666"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})
fig, ax = plt.subplots(figsize=(6.3, 4.2), dpi=200)
y = list(range(len(sessoes)))[::-1]
d = [s[1] for s in sessoes]; f = [s[2] for s in sessoes]
ax.barh(y, d, height=0.55, color=AZUL, edgecolor="white", linewidth=1.5, label="Distração", zorder=3)
ax.barh(y, f, left=d, height=0.55, color=LARANJA, edgecolor="white", linewidth=1.5, label="Fadiga", zorder=3)
for yi, di, fi in zip(y, d, f):
    ax.text(di + fi + 1, yi, str(di + fi), va="center", ha="left", fontsize=11, color="#222222")
ax.set_yticks(y); ax.set_yticklabels([s[0] for s in sessoes], color=CINZA)
ax.set_xlim(0, 140); ax.set_xticks(range(0, 141, 20))
ax.tick_params(axis="x", colors=CINZA)
ax.set_xlabel("Eventos recebidos pelo servidor")
ax.grid(axis="x", color="#E0E0E0", zorder=0)
for lado in ("top", "right"): ax.spines[lado].set_visible(False)
for lado in ("left", "bottom"): ax.spines[lado].set_color(CINZA)
ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2, frameon=False)
fig.tight_layout()
fig.savefig(sys.argv[1], dpi=200)
