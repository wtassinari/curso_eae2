"""Gera as figuras didáticas dos slides (estilo limpo, compatível com o tema)."""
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

rng = np.random.default_rng(2026)


def salvar(fig, nome):
    caminho = os.path.join(OUT, nome)
    fig.savefig(caminho)
    plt.close(fig)
    print("ok:", nome)


# ---------------------------------------------------------------- 1. Correlação
fig, eixos = plt.subplots(1, 4, figsize=(11, 3.1), sharex=True, sharey=True)
casos = [(0.92, "Forte e positiva"), (0.55, "Moderada e positiva"),
         (0.02, "Nenhuma"), (-0.78, "Forte e negativa")]
for ax, (r_alvo, titulo) in zip(eixos, casos):
    x = rng.normal(0, 1, 120)
    e = rng.normal(0, 1, 120)
    z = r_alvo * x + np.sqrt(1 - r_alvo ** 2) * e
    r_obs = np.corrcoef(x, z)[0, 1]
    ax.scatter(x, z, s=22, color=AZUL, alpha=0.65, edgecolor="white", linewidth=0.5)
    ax.set_title(f"{titulo}\nr = {r_obs:.2f}", fontsize=10.5)
    ax.set_xlabel("Variável X")
    ax.set_xticks([])
    ax.set_yticks([])
eixos[0].set_ylabel("Variável Y")
salvar(fig, "fig_correlacao_paineis.png")

# ---------------------------------------------------------------- 2. Anscombe
x1 = np.array([10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5])
y1 = np.array([8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68])
y2 = np.array([9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74])
y3 = np.array([7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73])
x4 = np.array([8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8])
y4 = np.array([6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89])
fig, eixos = plt.subplots(2, 2, figsize=(8.2, 6.2))
pares = [(x1, y1, "Conjunto 1"), (x1, y2, "Conjunto 2"), (x1, y3, "Conjunto 3"), (x4, y4, "Conjunto 4")]
for ax, (xx, yy, nome) in zip(eixos.ravel(), pares):
    ax.scatter(xx, yy, s=45, color=AZUL, alpha=0.8, edgecolor="white")
    a, b = np.polyfit(xx, yy, 1)
    xs = np.linspace(min(xx) - 0.5, max(xx) + 0.5, 50)
    ax.plot(xs, a * xs + b, color=VERDE, linewidth=2)
    ax.set_title(f"{nome} · r = {np.corrcoef(xx, yy)[0,1]:.2f}", fontsize=10.5)
    ax.set_ylim(2.5, 13.5)
    ax.set_xlim(2, 20)
salvar(fig, "fig_anscombe.png")

# ------------------------------------------------------- 3. Reta de regressão
n = 90
x = rng.uniform(20, 44, n)
y = 1200 + 95 * x + rng.normal(0, 380, n)
b, a = np.polyfit(x, y, 1)
fig, ax = plt.subplots(figsize=(8.4, 4.6))
ax.scatter(x, y, s=40, color=AZUL, alpha=0.7, edgecolor="white", zorder=3, label="Observações")
xs = np.linspace(20, 44, 100)
ax.plot(xs, b * xs + a, color=TERRA, linewidth=2.6, label=f"Ajuste: ŷ = {a:.0f} + {b:.0f}·x", zorder=4)
destaque = 4
for i in np.argsort(np.abs(y - (a + b * x)))[-destaque:]:
    ax.plot([x[i], x[i]], [y[i], a + b * x[i]], color=VERDE, linestyle="--", linewidth=1.8, zorder=2)
ax.plot([], [], color=VERDE, linestyle="--", linewidth=1.8, label="Resíduo (y − ŷ)")
ax.set_xlabel("Idade gestacional (semanas)")
ax.set_ylabel("Peso ao nascer (g)")
ax.legend(frameon=False, fontsize=9.5, loc="upper left")
salvar(fig, "fig_reta_ajuste.png")

# ------------------------------------------------------- 4. Pressupostos (4 painéis)
n = 220
x = rng.uniform(0, 10, n)
y = 3 + 0.8 * x + rng.normal(0, 1, n)
b, a = np.polyfit(x, y, 1)
yhat = a + b * x
res = y - yhat
fig, eixos = plt.subplots(2, 2, figsize=(9.6, 6.4))
eixos[0, 0].scatter(yhat, res, s=25, color=AZUL, alpha=0.6, edgecolor="white")
eixos[0, 0].axhline(0, color=TERRA, linewidth=1.6)
eixos[0, 0].set_title("Resíduos × valores ajustados")
eixos[0, 0].set_xlabel("Valores ajustados (ŷ)")
eixos[0, 0].set_ylabel("Resíduo")

# Q-Q normal sem scipy: quantis teóricos por aproximação de Acklam invertida
def quantil_normal(p):
    a = [-3.969683028665376e+01, 2.209460984245205e+02, -2.759285104469687e+02,
         1.383577518672690e+02, -3.066479806614716e+01, 2.506628277459239e+00]
    b = [-5.447609879822406e+01, 1.615858368580409e+02, -1.556989798598866e+02,
         6.680131188771972e+01, -1.328068155288572e+01]
    c = [-7.784894002430293e-03, -3.223964580411365e-01, -2.400758277161838e+00,
         -2.549732539343734e+00, 4.374664141464968e+00, 2.938163982698783e+00]
    d = [7.784695709041462e-03, 3.224671290700398e-01, 2.445134137142996e+00,
         3.754408661907416e+00]
    p = np.clip(p, 1e-9, 1 - 1e-9)
    q = p - 0.5
    r = q ** 2
    return (((((a[0] * r + a[1]) * r + a[2]) * r + a[3]) * r + a[4]) * r + a[5]) * q / \
           (((((b[0] * r + b[1]) * r + b[2]) * r + b[3]) * r + b[4]) * r + 1)


n_r = len(res)
probs = (np.arange(1, n_r + 1) - 0.5) / n_r
teoricos = quantil_normal(probs)
observados = np.sort(res - res.mean()) / res.std(ddof=1)
eixos[0, 1].scatter(teoricos, observados, s=22, color=AZUL, alpha=0.7, edgecolor="white")
eixos[0, 1].plot([teoricos.min(), teoricos.max()], [teoricos.min(), teoricos.max()],
                 color=TERRA, linewidth=1.8)
eixos[0, 1].set_title("Normal Q-Q")
eixos[0, 1].set_xlabel("Quantis teóricos")
eixos[0, 1].set_ylabel("Quantis observados")

eixos[1, 0].scatter(yhat, np.sqrt(np.abs(res / res.std(ddof=1))), s=25,
                    color=AZUL, alpha=0.6, edgecolor="white")
eixos[1, 0].set_title("Escala-localização")
eixos[1, 0].set_xlabel("Valores ajustados (ŷ)")
eixos[1, 0].set_ylabel("√|resíduo padronizado|")

eixos[1, 1].hist(res, bins=18, color=PALIDO, edgecolor=AZUL)
eixos[1, 1].set_title("Distribuição dos resíduos")
eixos[1, 1].set_xlabel("Resíduo")
eixos[1, 1].set_ylabel("Frequência")
fig.tight_layout()
salvar(fig, "fig_pressupostos.png")

# ------------------------------------------------------- 5. Curva logística
x = np.linspace(-6, 6, 300)
fig, ax = plt.subplots(figsize=(8.4, 4.4))
ax.plot(x, 1 / (1 + np.exp(-x)), color=AZUL, linewidth=2.6, label="Modelo logístico: p = 1/(1+e^(−z))")
ax.plot(x, np.clip(0.5 + 0.09 * x, 0, 1), color=TERRA, linestyle="--", linewidth=2.2,
        label="Modelo linear de probabilidade")
ax.set_xlabel("Preditor linear z = β₀ + β₁x")
ax.set_ylabel("Probabilidade do desfecho")
ax.set_ylim(-0.05, 1.05)
ax.legend(frameon=False, fontsize=9.5, loc="upper left")
salvar(fig, "fig_curva_logistica.png")

# ------------------------------------------------------- 6. Odds ratio ilustração
fig, ax = plt.subplots(figsize=(8.6, 3.2))
ax.axis("off")
tabela = [["", "Desfecho +", "Desfecho −"],
          ["Exposto", "a", "b"],
          ["Não exposto", "c", "d"]]
tab = ax.table(cellText=tabela, loc="center", cellLoc="center", bbox=[0.05, 0.35, 0.55, 0.55])
tab.auto_set_font_size(False)
tab.set_fontsize(12)
for (linha, col), celula in tab.get_celld().items():
    celula.set_edgecolor(PALIDO)
    if linha == 0 or col == 0:
        celula.set_facecolor("#EEF3F5")
        celula.set_text_props(weight="bold", color=AZUL)
ax.text(0.66, 0.62, "OR = (a/b) ÷ (c/d)", fontsize=15, color=AZUL, weight="bold")
ax.text(0.66, 0.42, "= (a × d) / (b × c)", fontsize=13, color=VERDE)
ax.text(0.66, 0.22, "OR = 1 → sem associação\nOR > 1 → maior chance no exposto\nOR < 1 → menor chance no exposto",
        fontsize=10, color=CINZA, linespacing=1.6)
salvar(fig, "fig_odds_ratio.png")

# ------------------------------------------------------- 7. Curva ROC
n = 400
score = np.concatenate([rng.normal(0.2, 1, n), rng.normal(1.1, 1, n)])
classe = np.concatenate([np.zeros(n), np.ones(n)])
ordem = np.argsort(-score)
classe_ord = classe[ordem]
tpr = np.cumsum(classe_ord) / classe_ord.sum()
fpr = np.cumsum(1 - classe_ord) / (1 - classe_ord).sum()
auc = np.trapezoid(tpr, fpr)
fig, ax = plt.subplots(figsize=(6.2, 5.2))
ax.plot([0, 1], [0, 1], linestyle="--", color=CINZA, linewidth=1.4, label="Aleatório (AUC = 0,5)")
ax.plot(np.r_[0, fpr], np.r_[0, tpr], color=AZUL, linewidth=2.6, label=f"Modelo (AUC ≈ {auc:.2f})")
ax.fill_between(np.r_[0, fpr], np.r_[0, tpr], color=AZUL, alpha=0.08)
ax.set_xlabel("1 − Especificidade (falsos positivos)")
ax.set_ylabel("Sensibilidade (verdadeiros positivos)")
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.legend(frameon=False, fontsize=9.5, loc="lower right")
salvar(fig, "fig_roc.png")

# ------------------------------------------------------- 8. Diagrama de confundimento
fig, ax = plt.subplots(figsize=(7.6, 3.6))
ax.axis("off")
ax.set_xlim(0, 10)
ax.set_ylim(0, 5)


def caixa(x, y, texto, cor=AZUL, largura=2.4, altura=0.9):
    ax.add_patch(plt.Rectangle((x - largura / 2, y - altura / 2), largura, altura,
                               facecolor="white", edgecolor=cor, linewidth=2, zorder=3))
    ax.text(x, y, texto, ha="center", va="center", fontsize=11, color=cor, weight="bold", zorder=4)


def seta(p1, p2, cor=VERDE, estilo="-", texto=None, desloc=(0, 0)):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle="-|>", mutation_scale=16, color=cor,
                                 linewidth=2, linestyle=estilo, zorder=2))
    if texto:
        ax.text((p1[0] + p2[0]) / 2 + desloc[0], (p1[1] + p2[1]) / 2 + desloc[1], texto,
                fontsize=9.5, color=CINZA, ha="center")


caixa(2, 1.1, "Exposição\n(tabagismo)")
caixa(8, 1.1, "Desfecho\n(baixo peso)")
caixa(5, 4.0, "Confundidor\n(renda familiar)")
seta((3.2, 1.5), (6.8, 1.5), cor=AZUL, texto="associação de interesse", desloc=(0, -0.32))
seta((4.0, 4.0), (2.6, 1.7))
seta((6.0, 4.0), (7.4, 1.7))
salvar(fig, "fig_dag_confundidor.png")

# ------------------------------------------------------- 9. Dispersão com confundidor
n = 160
renda = rng.normal(3, 1.2, n)
tabaco = (renda < 2.6).astype(float) + rng.normal(0, 0.35, n)
tabaco = np.clip(tabaco, 0, 1)
peso = 3600 - 480 * tabaco + 90 * renda + rng.normal(0, 260, n)
fig, eixos = plt.subplots(1, 2, figsize=(10.4, 4.2))
eixos[0].scatter(3.5 - 1.0 * tabaco + rng.normal(0, 0.05, n), peso, s=28,
                 c=np.where(tabaco > 0.5, TERRA, VERDE), alpha=0.7, edgecolor="white")
b, a = np.polyfit(tabaco, peso, 1)
eixos[0].set_title("Bruto: parece haver efeito protetor")
eixos[0].set_xlabel("Fumou na gestação (0 = não, 1 = sim)")
eixos[0].set_ylabel("Peso ao nascer (g)")
eixos[0].set_xticks([2.5, 3.5])
eixos[0].set_xticklabels(["Não", "Sim"])
eixos[1].scatter(renda, peso, s=28, color=AZUL, alpha=0.6, edgecolor="white")
for r0 in [1.5, 3.0, 4.5]:
    sel = np.abs(renda - r0) < 0.5
    bb, aa = np.polyfit(tabaco[sel], peso[sel], 1)
    xs = np.array([0, 1])
    eixos[1].plot(r0 + (xs - 0.5) * 0.9, aa + bb * xs, color=TERRA, linewidth=2)
eixos[1].set_title("Estratificado por renda: efeito negativo")
eixos[1].set_xlabel("Renda familiar (salários mínimos)")
eixos[1].set_ylabel("Peso ao nascer (g)")
fig.tight_layout()
salvar(fig, "fig_confundimento.png")
