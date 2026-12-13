"""Figuras do módulo de DAGs (estruturas fundamentais e critério de ajuste)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle

OUT = os.path.join(os.path.dirname(__file__), "..", "images")
AZUL = "#123E5A"
VERDE = "#2C7A6B"
CINZA = "#5A6B75"
RUBRO = "#8C2F39"

plt.rcParams.update({"font.family": "DejaVu Sans", "savefig.dpi": 200,
                     "savefig.bbox": "tight", "savefig.facecolor": "white"})


def no(ax, x, y, texto, cor=AZUL, largura=None, h=0.95, fs=10.5):
    """Desenha um nó retangular com largura proporcional ao texto."""
    if largura is None:
        largura = 0.42 * len(texto) + 1.2
    ax.add_patch(Rectangle((x - largura / 2, y - h / 2), largura, h, facecolor="white",
                           edgecolor=cor, linewidth=2, zorder=3))
    ax.text(x, y, texto, ha="center", va="center", fontsize=fs, color=cor,
            weight="bold", zorder=4)
    return largura


def seta(ax, p1, p2, cor=VERDE, estilo="-", lw=2, texto=None, desloc=(0, 0), fs=9.5):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle="-|>", mutation_scale=15,
                                 color=cor, linewidth=lw, linestyle=estilo, zorder=2,
                                 shrinkA=2, shrinkB=2))
    if texto:
        ax.text((p1[0] + p2[0]) / 2 + desloc[0], (p1[1] + p2[1]) / 2 + desloc[1],
                texto, fontsize=fs, color=CINZA, ha="center", va="center", zorder=5,
                bbox=dict(facecolor="white", edgecolor="none", pad=1.5))


# ------------------------------------------------ 1. Três estruturas fundamentais
fig, eixos = plt.subplots(1, 3, figsize=(13.5, 4.6))
for ax in eixos:
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 10)
    ax.axis("off")

# (a) Confundidor: C -> E, C -> D, E -> D
ax = eixos[0]
no(ax, 6, 8.2, "C")
no(ax, 2.2, 3.4, "E")
no(ax, 9.8, 3.4, "D")
seta(ax, (4.9, 7.85), (2.9, 3.95))
seta(ax, (7.1, 7.85), (9.1, 3.95))
seta(ax, (3.5, 3.4), (8.4, 3.4), cor=AZUL)
ax.set_title("Confundidor (fork)", fontsize=13, color=AZUL, weight="bold", pad=12)
ax.text(6, 1.3, "C influencia E e D.\nAjustar por C remove\no caminho espúrio.",
        ha="center", va="center", fontsize=10, color=CINZA, linespacing=1.6)

# (b) Mediador: E -> M -> D
ax = eixos[1]
no(ax, 1.7, 5.6, "E")
no(ax, 6, 5.6, "M")
no(ax, 10.3, 5.6, "D")
seta(ax, (2.9, 5.6), (4.4, 5.6), cor=AZUL)
seta(ax, (7.6, 5.6), (9.1, 5.6), cor=AZUL)
ax.set_title("Mediador (cadeia)", fontsize=13, color=AZUL, weight="bold", pad=12)
ax.text(6, 3.0, "O efeito de E passa por M.\nAjustar por M bloqueia parte\ndo efeito que queremos medir.",
        ha="center", va="center", fontsize=10, color=CINZA, linespacing=1.6)

# (c) Colisor: E -> C, D -> C
ax = eixos[2]
no(ax, 2.2, 7.6, "E")
no(ax, 9.8, 7.6, "D")
no(ax, 6, 3.0, "C", cor=RUBRO)
seta(ax, (3.0, 7.2), (5.1, 3.7), cor=AZUL)
seta(ax, (9.0, 7.2), (6.9, 3.7), cor=AZUL)
ax.set_title("Colisor (collider)", fontsize=13, color=AZUL, weight="bold", pad=12)
ax.text(6, 9.3, "E e D causam C", ha="center", va="center", fontsize=10, color=CINZA)
ax.text(6, 1.0, "Ajustar por C CRIA uma\nassociação que não existe.",
        ha="center", va="center", fontsize=10, color=RUBRO, linespacing=1.6)

fig.tight_layout()
fig.savefig(os.path.join(OUT, "fig_dag_estruturas.png"))
plt.close(fig)
print("ok: fig_dag_estruturas.png")

# ------------------------------------------------ 2. Caminho de porta dos fundos
fig, ax = plt.subplots(figsize=(8.2, 4.6))
ax.set_xlim(0, 12)
ax.set_ylim(0, 10)
ax.axis("off")
no(ax, 6, 8.3, "Renda", cor=CINZA)
no(ax, 1.9, 3.2, "Pré-natal inadequado")
no(ax, 10.1, 3.2, "Baixo peso")
seta(ax, (5.0, 7.95), (2.6, 3.8), estilo="--", cor=RUBRO, lw=2.2)
seta(ax, (7.0, 7.95), (9.4, 3.8), estilo="--", cor=RUBRO, lw=2.2)
seta(ax, (3.9, 3.2), (8.1, 3.2), cor=AZUL, lw=2.6)
ax.text(6, 5.6, "caminho de trás (porta dos fundos)", fontsize=10.5, color=RUBRO,
        ha="center", va="center", style="italic",
        bbox=dict(facecolor="white", edgecolor="none", pad=2))
ax.text(6, 1.9, "caminho causal de interesse", fontsize=10.5, color=AZUL,
        ha="center", va="center",
        bbox=dict(facecolor="white", edgecolor="none", pad=2))
ax.text(6, 9.6, "Para estimar o efeito de E sobre D, é preciso fechar o caminho de trás",
        fontsize=10.5, color=CINZA, ha="center", va="center")
fig.savefig(os.path.join(OUT, "fig_dag_backdoor.png"))
plt.close(fig)
print("ok: fig_dag_backdoor.png")

# ------------------------------------------------ 3. Ajuste correto x incorreto
fig, eixos = plt.subplots(1, 3, figsize=(14, 5.0))
for ax in eixos:
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 11)
    ax.axis("off")


def cenario(ax, ajuste, titulo, cor_titulo, nota, cor_nota, cor_ajuste, texto_ajuste):
    no(ax, 6, 9.3, "Escolaridade", cor=CINZA)
    no(ax, 2.0, 5.6, "Pré-natal")
    no(ax, 10.0, 5.6, "Baixo peso")
    no(ax, 6, 1.5, texto_ajuste, cor=cor_ajuste)
    seta(ax, (4.9, 8.95), (2.7, 6.2))
    seta(ax, (7.1, 8.95), (9.3, 6.2))
    seta(ax, (3.6, 5.6), (8.4, 5.6), cor=AZUL, lw=2.6)
    seta(ax, (5.2, 1.9), (2.6, 5.0), estilo="--", cor=RUBRO, lw=2)
    seta(ax, (6.8, 1.9), (9.4, 5.0), estilo="--", cor=RUBRO, lw=2)
    ax.set_title(titulo, fontsize=12, color=cor_titulo, weight="bold", pad=12)
    ax.text(6, 7.5, nota, ha="center", va="center", fontsize=10, color=cor_nota,
            weight="bold", bbox=dict(facecolor="white", edgecolor="none", pad=2))


cenario(eixos[0], None, "(a) O DAG do problema", AZUL,
        "caminhos de trás abertos", CINZA, CINZA, "Renda")
cenario(eixos[1], None, "(b) Ajuste correto", VERDE,
        "caminhos de trás fechados", VERDE, VERDE, "Renda")
cenario(eixos[2], None, "(c) Ajuste por mediador", RUBRO,
        "bloqueia parte do efeito", RUBRO, RUBRO, "Consultas")

# marcas de "fechado" no painel (b)
eixos[1].text(4.0, 3.2, "✕", fontsize=15, color=VERDE, ha="center", va="center", zorder=6)
eixos[1].text(8.0, 3.2, "✕", fontsize=15, color=VERDE, ha="center", va="center", zorder=6)

fig.tight_layout()
fig.savefig(os.path.join(OUT, "fig_dag_ajuste.png"))
plt.close(fig)
print("ok: fig_dag_ajuste.png")
