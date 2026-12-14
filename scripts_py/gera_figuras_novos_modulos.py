"""Figuras didáticas dos módulos de ANOVA e de qui-quadrado.

Mesmo estilo de gera_figuras.py: fundo branco, paleta do curso, sem moldura
superior/direita. Gera quatro arquivos em images/:

  fig_anova_entre_dentro.png      variação entre grupos x dentro dos grupos
  fig_anova_distribuicao_f.png    distribuição F(2, 897) e a estatística observada
  fig_qui_quadrado_esperado.png   tabela 2x2: observado x esperado
  fig_qui_quadrado_distribuicao.png  distribuições qui-quadrado com a cauda
"""
import os

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

OUT = os.path.join(os.path.dirname(__file__), "..", "images")
os.makedirs(OUT, exist_ok=True)

AZUL = "#123E5A"
VERDE = "#2C7A6B"
CINZA = "#5A6B75"
TERRA = "#B4553F"
PALIDO = "#D7DEE3"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "axes.edgecolor": CINZA,
    "axes.labelcolor": "#1C2B33",
    "axes.titlesize": 12,
    "axes.titleweight": "bold",
    "axes.titlecolor": AZUL,
    "xtick.color": CINZA,
    "ytick.color": CINZA,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 200,
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
    "savefig.facecolor": "white",
})


def salvar(fig, nome):
    fig.savefig(os.path.join(OUT, nome))
    plt.close(fig)
    print("ok:", nome)


# ------------------------------------------------- 1. Entre x dentro (ANOVA)
rng = np.random.default_rng(7)
medias = {"Fundamental": 3189, "Médio": 3267, "Superior": 3391}
cores = {"Fundamental": AZUL, "Médio": VERDE, "Superior": TERRA}
grande_media = 3266

fig, ax = plt.subplots(figsize=(8.6, 4.6))
for i, (grupo, media) in enumerate(medias.items()):
    pontos = rng.normal(media, 470, 14)
    x = i + rng.uniform(-0.16, 0.16, len(pontos))
    ax.scatter(x, pontos, s=34, color=cores[grupo], alpha=0.55,
               edgecolor="white", linewidth=0.6, zorder=2)
    ax.hlines(media, i - 0.3, i + 0.3, color=cores[grupo], linewidth=2.6, zorder=3)
    deslocamento = -45 if i == 0 else 40
    ax.text(i + 0.32, media + deslocamento, f"{media:,}".replace(",", ".") + " g",
            ha="left", va="top" if i == 0 else "bottom", fontsize=9.5,
            color=cores[grupo], fontweight="bold")

ax.axhline(grande_media, color=CINZA, linestyle="--", linewidth=1.2, zorder=1)
ax.text(-0.47, grande_media + 25, "média geral", ha="left", va="bottom",
        fontsize=9.5, color=CINZA)

# seta: variação ENTRE grupos (da média geral até a média do Superior)
ax.add_patch(FancyArrowPatch((2.62, grande_media), (2.62, medias["Superior"]),
                             arrowstyle="<->", mutation_scale=13,
                             color=AZUL, linewidth=1.6))
ax.text(2.68, (grande_media + medias["Superior"]) / 2, "entre\ngrupos",
        fontsize=9.5, color=AZUL, va="center", ha="left")

# seta: variação DENTRO do grupo (ponto até a média do Fundamental)
offsets = ax.collections[0].get_offsets()
distante = np.argmax(np.abs(offsets[:, 1] - medias["Fundamental"]))
x0, y0 = offsets[distante]
ax.add_patch(FancyArrowPatch((x0, y0), (x0, medias["Fundamental"]),
                             arrowstyle="<->", mutation_scale=12,
                             color=TERRA, linewidth=1.4, linestyle="-"))
ax.text(x0 - 0.08, (y0 + medias["Fundamental"]) / 2, "dentro", fontsize=9.5,
        color=TERRA, ha="right", va="center")

ax.set_xticks(range(3))
ax.set_xticklabels(list(medias))
ax.set_xlim(-0.55, 3.05)
ax.set_ylabel("Peso ao nascer (g)")
ax.set_title("A ANOVA compara as duas fontes de variação")
ax.grid(axis="y", color=PALIDO, linewidth=0.7, zorder=0)
ax.set_axisbelow(True)
salvar(fig, "fig_anova_entre_dentro.png")


# ------------------------------------- 2. Distribuição F(2, 897) (ANOVA)
# densidades calculadas com as fórmulas fechadas (sem dependência de scipy)
from math import lgamma, log, exp  # noqa: E402


def f_pdf(x, d1, d2):
    """Densidade da distribuição F com d1 e d2 graus de liberdade."""
    num = (d1 / 2) * log(d1 / d2) + (d1 / 2 - 1) * np.log(x)
    den = lgamma(d1 / 2) + lgamma(d2 / 2) - lgamma((d1 + d2) / 2)
    return np.exp(num - den - ((d1 + d2) / 2) * np.log1p(d1 * x / d2))


def chi2_pdf(x, gl):
    """Densidade da distribuição qui-quadrado com gl graus de liberdade."""
    return np.exp((gl / 2 - 1) * np.log(x) - x / 2 - (gl / 2) * log(2) - lgamma(gl / 2))


gl1, gl2 = 2, 897
x = np.linspace(0.001, 12, 1200)
dens = f_pdf(x, gl1, gl2)
f_crit = 3.00576          # qf(0.95, 2, 897) calculado no R
f_obs = 10.51

fig, ax = plt.subplots(figsize=(8.4, 3.9))
ax.plot(x, dens, color=AZUL, linewidth=2.2)
ax.fill_between(x[(x >= f_crit) & (x <= 6)], dens[(x >= f_crit) & (x <= 6)],
                color=TERRA, alpha=0.35, label="5% da distribuição (região de rejeição)")
ax.axvline(f_crit, color=TERRA, linestyle="--", linewidth=1.4)
ax.text(f_crit + 0.06, max(dens) * 0.55, f"F crítico = {f_crit:.2f}",
        color=TERRA, fontsize=10)
ax.axvline(f_obs, color=VERDE, linewidth=2)
ax.annotate(f"F observado = {f_obs:.2f}", xy=(f_obs, 0.012),
            xytext=(f_obs - 0.2, max(dens) * 0.42), ha="right", color=VERDE,
            fontsize=10, fontweight="bold",
            arrowprops=dict(arrowstyle="-|>", color=VERDE, linewidth=1.2))
ax.set_xlim(0, 12)
ax.set_xlabel("Estatística F")
ax.set_ylabel("Densidade")
ax.set_yticks([])
ax.set_title("Se H₀ é verdadeira, F segue uma distribuição F com (2, 897) graus de liberdade")
ax.legend(frameon=False, fontsize=9.5, loc="upper right")
salvar(fig, "fig_anova_distribuicao_f.png")


# ------------------------------- 3. Observado x esperado (tabela 2x2)
obs = np.array([[311, 9], [530, 50]])
esp = np.array([[299, 21], [542, 38]])
contrib = (obs - esp) ** 2 / esp

fig, ax = plt.subplots(figsize=(8.6, 4.2))
ax.set_xlim(0, 2)
ax.set_ylim(2, -0.3)
ax.axis("off")
for i in range(2):
    for j in range(2):
        intensidade = min(contrib[i, j] / contrib.max(), 1)
        cor = plt.cm.Blues(0.12 + 0.55 * intensidade)
        escura = intensidade > 0.6
        cor_num = "white" if escura else AZUL
        cor_aux = "#EDEFF1" if escura else CINZA
        ax.add_patch(plt.Rectangle((j, i), 1, 1, facecolor=cor,
                                   edgecolor="white", linewidth=3))
        ax.text(j + 0.5, i + 0.38, f"{obs[i, j]}", ha="center", va="center",
                fontsize=19, color=cor_num, fontweight="bold")
        ax.text(j + 0.5, i + 0.68, f"esperado: {esp[i, j]:.0f}",
                ha="center", va="center", fontsize=10.5, color=cor_aux)
        ax.text(j + 0.5, i + 0.88, f"contribui {contrib[i, j]:.2f}",
                ha="center", va="center", fontsize=9,
                color="#F3D3CB" if escura else TERRA)

ax.text(-0.06, 0.5, "Pré-natal\ninadequado: NÃO", ha="right", va="center",
        fontsize=10.5, color="#1C2B33")
ax.text(-0.06, 1.5, "Pré-natal\ninadequado: SIM", ha="right", va="center",
        fontsize=10.5, color="#1C2B33")
ax.text(0.5, -0.17, "Baixo peso: NÃO", ha="center", va="center", fontsize=10.5)
ax.text(1.5, -0.17, "Baixo peso: SIM", ha="center", va="center", fontsize=10.5)
ax.set_title("Observado, esperado e contribuição de cada célula para o χ²", pad=26)
salvar(fig, "fig_qui_quadrado_esperado.png")


# ------------------------- 4. Distribuições qui-quadrado e a cauda observada
fig, ax = plt.subplots(figsize=(8.4, 3.9))
xs = np.linspace(0.001, 14, 800)
cores_gl = {1: AZUL, 2: VERDE, 4: CINZA}
for gl, cor in cores_gl.items():
    ax.plot(xs, chi2_pdf(xs, gl), color=cor, linewidth=2,
            label=f"{gl} grau{'s' if gl > 1 else ''} de liberdade")
chi_obs = 11.36
ax.fill_between(xs[xs >= chi_obs], chi2_pdf(xs[xs >= chi_obs], 1),
                color=TERRA, alpha=0.35)
ax.axvline(chi_obs, color=TERRA, linewidth=1.8, linestyle="--")
ax.text(chi_obs - 0.35, 0.30, f"χ² observado = {chi_obs:.2f}", color=TERRA,
        ha="right", fontsize=10, fontweight="bold")
ax.text(chi_obs + 0.35, 0.24, "p = 0,00075", color=TERRA, fontsize=10)
ax.set_xlim(0, 13.6)
ax.set_ylim(0, 0.52)
ax.set_xlabel("Estatística qui-quadrado")
ax.set_ylabel("Densidade")
ax.set_yticks([])
ax.set_title("Quanto maior o χ², menor a chance de observar tal valor se não houver associação")
ax.legend(frameon=False, fontsize=9.5)
salvar(fig, "fig_qui_quadrado_distribuicao.png")
