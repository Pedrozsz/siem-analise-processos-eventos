"""Gera o diagrama da topologia do laboratório (01-topologia.png).

Uso: python3 gerar_topologia.py <caminho_de_saida.png>
"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

out = sys.argv[1] if len(sys.argv) > 1 else "01-topologia.png"

INK, MUTED = "#1F2937", "#6B7280"
RED, AMBER, TEAL, BLUE, GREEN = "#B91C1C", "#B45309", "#0F766E", "#1D4ED8", "#15803D"

fig, ax = plt.subplots(figsize=(12, 6.75), dpi=150)
ax.set_xlim(0, 100); ax.set_ylim(0, 56.25); ax.axis("off")
fig.patch.set_facecolor("white")

def box(x, y, w, h, color, title, lines):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=1.4",
                                fc="#FFFFFF", ec=color, lw=2.2))
    ax.add_patch(FancyBboxPatch((x, y + h - 4.2), w, 4.2, boxstyle="round,pad=0.3,rounding_size=1.4",
                                fc=color, ec=color, lw=2.2))
    ax.text(x + w / 2, y + h - 2.1, title, ha="center", va="center", color="white",
            fontsize=12, fontweight="bold")
    for i, (txt, bold) in enumerate(lines):
        ax.text(x + w / 2, y + h - 7.2 - i * 2.9, txt, ha="center", va="center", color=INK,
                fontsize=10.5 if not bold else 11.5, fontweight="bold" if bold else "normal")

def arrow(p1, p2, color, style="-", lw=2.4):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle="-|>", mutation_scale=18, color=color,
                                 lw=lw, linestyle=style, shrinkA=2, shrinkB=2))

def label(x, y, txt, color):
    ax.text(x, y, txt, ha="center", va="center", fontsize=9.5, color=color, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.35", fc="white", ec=color, lw=1))

ax.text(50, 53.6, "Topologia do laboratório · Wazuh SIEM", ha="center", fontsize=16,
        fontweight="bold", color=INK)
ax.text(50, 50.6, "Rede 192.168.197.0/24", ha="center", fontsize=11, color=MUTED)

box(4, 27, 28, 18, RED, "WindowsVM · Atacante",
    [("192.168.197.130", True), ("Pedro-Windows", False), ("Agente Wazuh · Windows 10", False)])
box(68, 27, 28, 18, AMBER, "UbuntuLinux · Vítima",
    [("192.168.197.129", True), ("Pedro-Linux (agente UbuntuUser)", False), ("Ubuntu 26.04.1 LTS · SSH (22)", False)])
box(35, 3, 30, 17, TEAL, "WazuhServer",
    [("192.168.197.128", True), ("pedroPC", False), ("Manager + Indexer + Dashboard", False)])

# ataque
arrow((32.8, 36.5), (67.2, 36.5), RED)
label(50, 39.2, "Ataque: SSH (22/tcp), força bruta", RED)
# eventos dos agentes
arrow((18, 26.7), (34.8, 14.5), BLUE)
label(10.5, 21.5, "Eventos do agente\n(1514/tcp)", BLUE)
arrow((75, 26.7), (65.2, 15.5), BLUE)
label(61.5, 23.6, "Eventos do agente\n(1514/tcp)", BLUE)
# active response
arrow((65.2, 6.5), (91, 26.7), GREEN, style=(0, (5, 3)))
label(88.5, 12.5, "Active Response\n(firewall-drop)", GREEN)

# legenda
ax.text(4, 12.2, "Legenda", fontsize=10, fontweight="bold", color=INK)
for i, (c, t, st) in enumerate([(RED, "Ataque", "-"), (BLUE, "Telemetria", "-"), (GREEN, "Resposta automática", "--")]):
    y = 9.4 - i * 2.8
    ax.plot([4, 8.5], [y, y], color=c, lw=2.4, linestyle=st)
    ax.text(10, y, t, va="center", fontsize=9.5, color=INK)

fig.savefig(out, bbox_inches="tight", pad_inches=0.3, facecolor="white")
print("gerado:", out)
