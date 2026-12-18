"""Diagramas do texto do TCC, em docs/monografia/figuras/.

- fluxo.png: fluxo do experimento, do simulador ao relatório;
- arquitetura_testes.png: computador, máquina virtual, contêineres, redes e volumes dos testes
  (Fase 11, pedido da banca).

Usa os mesmos tokens de cor e tipografia das figuras da avaliação (evaluation.plots).
Uso (serviço `analise`): python docs/monografia/diagramas.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

from evaluation.plots import AXIS, INK, SECONDARY, SEQUENTIAL, SURFACE

OUT = Path(__file__).resolve().parent / "figuras" / "fluxo.png"
WIDTH_IN, HEIGHT_IN, DPI = 6.3, 3.3, 300
BOX_W, BOX_H = 0.205, 0.17
LAB_FILL, SACLA_FILL, EVAL_FILL = "#eeede8", SEQUENTIAL[0], "#f6f1e3"
ROWS = {"Laboratório": 0.80, "SACLA": 0.49, "Avaliação": 0.17}
COLUMNS = (0.19, 0.42, 0.65, 0.88)

BOXES = {
    "simulador": ("Laboratório", 0, "Simulador", "usuários, ruído\ne anomalias", LAB_FILL),
    "executor": ("Laboratório", 1, "Executor", "comandos SQL\nreais", LAB_FILL),
    "postgres": ("Laboratório", 2, "PostgreSQL 18", "Pagila; jsonlog\ne auto_explain", LAB_FILL),
    "retime": ("Laboratório", 3, "Remapeamento", "horários\nsimulados", LAB_FILL),
    "leitura": ("SACLA", 0, "Leitura", "linhas do log\nviram eventos", SACLA_FILL),
    "janelas": ("SACLA", 1, "Janelas de 5 min", "28 atributos;\nhistórico do usuário", SACLA_FILL),
    "modelo": ("SACLA", 2, "Isolation Forest", "escore e\nlimiar", SACLA_FILL),
    "relatorio": ("SACLA", 3, "Relatório", "alertas explicados\ne episódios", SACLA_FILL),
    "manifesto": ("Avaliação", 0, "Manifesto", "rótulos, fora\ndo log", EVAL_FILL),
    "avaliacao": ("Avaliação", 2, "Avaliação", "métricas, regras\ne estatística", EVAL_FILL),
}
ARROWS = [
    ("simulador", "executor"),
    ("executor", "postgres"),
    ("postgres", "retime"),
    ("leitura", "janelas"),
    ("janelas", "modelo"),
    ("modelo", "relatorio"),
    ("manifesto", "avaliacao"),
    ("modelo", "avaliacao"),
]
GUTTER = 0.035  # afastamento das setas em ângulo reto em relação às caixas


def center(key: str) -> tuple[float, float]:
    row, column, *_ = BOXES[key]
    return COLUMNS[column], ROWS[row]


def elbow(ax: plt.Axes, points: list[tuple[float, float]]) -> None:
    """Seta em ângulo reto: segmentos retos e a ponta no último trecho."""
    xs, ys = zip(*points[:-1], strict=True)
    ax.plot(xs, ys, color=SECONDARY, linewidth=0.9, solid_capstyle="butt")
    ax.add_patch(
        FancyArrowPatch(points[-2], points[-1], arrowstyle="-|>", mutation_scale=9,
                        color=SECONDARY, linewidth=0.9, shrinkA=0, shrinkB=1)
    )


def main() -> None:
    plt.rcParams.update({"font.family": "sans-serif", "font.size": 7.5})
    fig = plt.figure(figsize=(WIDTH_IN, HEIGHT_IN), facecolor=SURFACE)
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    for name, y in ROWS.items():
        ax.text(0.008, y, name, rotation=90, ha="left", va="center", color=SECONDARY,
                fontsize=8, fontweight="bold")
    for key, (_, _, title, detail, fill) in BOXES.items():
        x, y = center(key)
        ax.add_patch(
            FancyBboxPatch(
                (x - BOX_W / 2, y - BOX_H / 2), BOX_W, BOX_H,
                boxstyle="round,pad=0,rounding_size=0.015",
                facecolor=fill, edgecolor=AXIS, linewidth=0.8,
            )
        )
        ax.text(x, y + 0.035, title, ha="center", va="center", color=INK, fontsize=8,
                fontweight="bold")
        ax.text(x, y - 0.03, detail, ha="center", va="center", color=SECONDARY, fontsize=7,
                linespacing=1.2)
    for start, end in ARROWS:
        (x0, y0), (x1, y1) = center(start), center(end)
        if y0 == y1:  # mesma linha: da borda direita à esquerda
            a, b = (x0 + BOX_W / 2, y0), (x1 - BOX_W / 2, y1)
        else:  # mesma coluna: de cima para baixo
            a, b = (x0, y0 - BOX_H / 2), (x1, y1 + BOX_H / 2)
        ax.add_patch(
            FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=9, color=SECONDARY,
                            linewidth=0.9, shrinkA=1, shrinkB=1)
        )
    # Remapeamento -> leitura: desce, corre entre as linhas e desce de novo.
    (rx, ry), (lx, ly) = center("retime"), center("leitura")
    middle = ((ry - BOX_H / 2) + (ly + BOX_H / 2)) / 2
    elbow(ax, [(rx, ry - BOX_H / 2), (rx, middle), (lx, middle), (lx, ly + BOX_H / 2)])
    # Simulador -> manifesto: pela esquerda das caixas, sem cruzar a leitura.
    (sx, sy), (mx, my) = center("simulador"), center("manifesto")
    side = sx - BOX_W / 2 - GUTTER
    elbow(ax, [(sx - BOX_W / 2, sy), (side, sy), (side, my), (mx - BOX_W / 2, my)])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, dpi=DPI, facecolor=SURFACE)
    print(f"ok {OUT}")


# --- Arquitetura dos testes --------------------------------------------------------------------

ARCH_OUT = OUT.parent / "arquitetura_testes.png"
ARCH_HEIGHT_IN = 4.1
VOLUME_FILL, FOLDER_FILL = "#ffffff", "#f6f1e3"
# (x0, y0, x1, y1) em coordenadas da figura (0 a 1)
HOST = (0.005, 0.005, 0.995, 0.995)
VM = (0.025, 0.315, 0.975, 0.905)
FOLDER = (0.025, 0.025, 0.975, 0.255)
ARCH_BOXES = {
    "sacla": ((0.055, 0.62, 0.305, 0.835), LAB_FILL, "Contêiner sacla",
              "simulador e executor\nPython 3.13.17\nIPs 172.30.{10,20,30}.50"),
    "db": ((0.695, 0.62, 0.945, 0.835), LAB_FILL, "Contêiner db",
           "PostgreSQL 18.6 e Pagila\nlog jsonlog (Apêndice A)\nIPs 172.30.{10,20,30}.10"),
    "analise": ((0.055, 0.355, 0.305, 0.545), SACLA_FILL, "Contêiner analise",
                "SACLA e avaliação\nsem rede fixa e\nsem acesso ao banco"),
    "pglogs": ((0.395, 0.385, 0.605, 0.525), VOLUME_FILL, "Volume pglogs",
               "arquivos do jsonlog"),
    "pgdata": ((0.735, 0.385, 0.945, 0.525), VOLUME_FILL, "Volume pgdata", "dados do banco"),
    "runs": ((0.055, 0.07, 0.48, 0.215), FOLDER_FILL, "data/runs/<execução>/",
             "retimed/: log remapeado\nmanifest.csv: rótulos"),
    "results": ((0.52, 0.07, 0.945, 0.215), FOLDER_FILL, "results/",
                "tabelas, figuras e relatórios,\nversionados no Git"),
}
NETWORKS = (
    ("rede_lan", "172.30.10.0/24"),
    ("rede_app", "172.30.20.0/24"),
    ("rede_externa", "172.30.30.0/24"),
)


def frame(ax: plt.Axes, rect: tuple[float, float, float, float], label: str,
          dashed: bool = False, label_at_bottom: bool = False) -> None:
    """Moldura com rótulo no canto esquerdo, em cima ou embaixo (computador, máquina virtual,
    pasta)."""
    x0, y0, x1, y1 = rect
    ax.add_patch(
        FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle="round,pad=0,rounding_size=0.012",
                       facecolor="none", edgecolor=SECONDARY if not dashed else AXIS,
                       linewidth=0.8, linestyle="--" if dashed else "-")
    )
    y, va = (y0 + 0.012, "bottom") if label_at_bottom else (y1 - 0.022, "top")
    ax.text(x0 + 0.012, y, label, ha="left", va=va, color=SECONDARY, fontsize=6.8,
            fontweight="bold")


def arch_box(ax: plt.Axes, key: str) -> None:
    (x0, y0, x1, y1), fill, title, detail = ARCH_BOXES[key]
    ax.add_patch(
        FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle="round,pad=0,rounding_size=0.012",
                       facecolor=fill, edgecolor=AXIS, linewidth=0.8)
    )
    cx, top = (x0 + x1) / 2, y1 - 0.025
    ax.text(cx, top, title, ha="center", va="top", color=INK, fontsize=7.5, fontweight="bold")
    ax.text(cx, top - 0.045, detail, ha="center", va="top", color=SECONDARY, fontsize=6.5,
            linespacing=1.25)


def edge(key: str, side: str, at: float = 0.5) -> tuple[float, float]:
    """Ponto na borda de uma caixa: side em {top, bottom, left, right}; at de 0 a 1."""
    (x0, y0, x1, y1), *_ = ARCH_BOXES[key]
    if side in ("top", "bottom"):
        return x0 + at * (x1 - x0), y1 if side == "top" else y0
    return (x0 if side == "left" else x1), y0 + at * (y1 - y0)


def note(ax: plt.Axes, x: float, y: float, text: str, ha: str = "left") -> None:
    ax.text(x, y, text, ha=ha, va="center", color=SECONDARY, fontsize=6.2, style="italic")


def arquitetura() -> None:
    plt.rcParams.update({"font.family": "sans-serif", "font.size": 7.5})
    fig = plt.figure(figsize=(WIDTH_IN, ARCH_HEIGHT_IN), facecolor=SURFACE)
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    frame(ax, HOST, "Computador: Windows 11 Pro, AMD Ryzen 7 7800X3D (8 núcleos), 32 GB de RAM, "
                    "SSD NVMe")
    frame(ax, VM, "Docker Desktop com WSL 2: máquina virtual Linux (16 processadores lógicos, "
                  "cerca de 15 GiB)")
    frame(ax, FOLDER, "Pasta do projeto no Windows, montada em /app nos contêineres",
          dashed=True, label_at_bottom=True)
    for key in ARCH_BOXES:
        arch_box(ax, key)
    # Três redes Docker entre o executor e o servidor: cada conexão usa a do perfil do usuário.
    (sx, _), (dx, _) = edge("sacla", "right"), edge("db", "left")
    for i, (name, subnet) in enumerate(NETWORKS):
        y = 0.79 - i * 0.06
        ax.plot([sx, dx], [y, y], color=SECONDARY, linewidth=0.9)
        ax.text((sx + dx) / 2, y + 0.008, f"{name}  {subnet}", ha="center", va="bottom",
                color=INK, fontsize=6.4)
    note(ax, (sx + dx) / 2, 0.637, "conexões SQL pela rede do perfil", ha="center")
    # db grava o log e os dados nos volumes.
    for target, at in (("pgdata", 0.6),):
        ax.add_patch(FancyArrowPatch(edge("db", "bottom", at), edge(target, "top", 0.5),
                                     arrowstyle="-|>", mutation_scale=9, color=SECONDARY,
                                     linewidth=0.9, shrinkA=1, shrinkB=1))
    bx, by = edge("db", "bottom", 0.15)
    px, py = edge("pglogs", "right", 0.6)
    elbow(ax, [(bx, by), (bx, py), (px, py)])
    note(ax, bx + 0.008, (by + py) / 2 + 0.01, "grava")
    # sacla lê o log (somente leitura) e grava a execução na pasta do projeto.
    lx, ly = edge("pglogs", "top", 0.3)
    ux, uy = edge("sacla", "bottom", 0.75)
    mid = 0.578
    elbow(ax, [(lx, ly), (lx, mid), (ux, mid), (ux, uy)])
    note(ax, (lx + ux) / 2, mid + 0.016, "lê o jsonlog (somente leitura)", ha="center")
    s0x, s0y = edge("sacla", "left", 0.5)
    side = 0.04
    r0x, r0y = edge("runs", "top", 0.08)
    elbow(ax, [(s0x, s0y), (side, s0y), (side, 0.238), (r0x, 0.238), (r0x, r0y)])
    note(ax, side + 0.006, 0.272, "grava")
    # analise lê a execução e grava os resultados.
    up_x = 0.18  # mesma abscissa nas duas caixas: seta vertical
    start, end = (up_x, edge("runs", "top")[1]), (up_x, edge("analise", "bottom")[1])
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=9,
                                 color=SECONDARY, linewidth=0.9, shrinkA=1, shrinkB=1))
    note(ax, up_x + 0.008, 0.272, "lê")
    ax0, ay0 = edge("analise", "bottom", 0.85)
    rx, ry = edge("results", "top", 0.3)
    low = 0.335  # entre a caixa da análise e a borda da máquina virtual
    elbow(ax, [(ax0, ay0), (ax0, low), (rx, low), (rx, ry)])
    note(ax, rx + 0.008, 0.272, "grava")
    ARCH_OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(ARCH_OUT, dpi=DPI, facecolor=SURFACE)
    print(f"ok {ARCH_OUT}")


if __name__ == "__main__":
    main()
    arquitetura()
