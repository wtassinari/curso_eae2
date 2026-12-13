"""Figura didática: tabela 2x2 para o cálculo do odds ratio.

A fórmula e a interpretação ficam no texto do slide (em LaTeX), para evitar
duplicação e sobreposição de textos.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = os.path.join(os.path.dirname(__file__), "..", "images")
AZUL = "#123E5A"
PALIDO = "#D7DEE3"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 12,
    "figure.dpi": 200,
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
    "savefig.facecolor": "white",
})

fig, ax = plt.subplots(figsize=(5.6, 3.4))
ax.axis("off")

tabela = [["", "Desfecho +", "Desfecho −"],
          ["Exposto", "a", "b"],
          ["Não exposto", "c", "d"]]
tab = ax.table(cellText=tabela, loc="center", cellLoc="center",
               bbox=[0.0, 0.0, 1.0, 1.0])
tab.auto_set_font_size(False)
tab.set_fontsize(13)
for (linha, col), celula in tab.get_celld().items():
    celula.set_edgecolor(PALIDO)
    celula.set_linewidth(1.2)
    if linha == 0 or col == 0:
        celula.set_facecolor("#EEF3F5")
        celula.set_text_props(weight="bold", color=AZUL)

fig.savefig(os.path.join(OUT, "fig_odds_ratio.png"))
plt.close(fig)
print("ok: fig_odds_ratio.png")
