"""Generate the paper's theorem map and exact strong-coupling comparison plot."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT = Path(__file__).resolve().parent
NAVY = "#24476B"
BLUE = "#4C78A8"
PALE_BLUE = "#EAF1F7"
GREEN = "#3F7D5A"
PALE_GREEN = "#EAF3ED"
ORANGE = "#C86E24"
PALE_ORANGE = "#FBF0E5"
INK = "#252B31"
MUTED = "#58636D"


def set_style():
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 10,
            "axes.labelcolor": INK,
            "text.color": INK,
            "xtick.color": MUTED,
            "ytick.color": MUTED,
            "axes.edgecolor": "#AAB2B9",
            "savefig.facecolor": "white",
            "figure.facecolor": "white",
        }
    )


def save(fig, stem):
    fig.savefig(OUT / f"{stem}.pdf", bbox_inches="tight")
    fig.savefig(OUT / f"{stem}.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


def box(ax, xy, width, height, face, edge, title, detail):
    x, y = xy
    patch = FancyBboxPatch(
        (x, y), width, height,
        boxstyle="round,pad=0.04,rounding_size=0.12",
        linewidth=1.5, edgecolor=edge, facecolor=face,
    )
    ax.add_patch(patch)
    ax.text(x + width / 2, y + height * 0.66, title,
            ha="center", va="center", fontsize=10.5, weight="bold", color=edge)
    ax.text(x + width / 2, y + height * 0.33, detail,
            ha="center", va="center", fontsize=9.0, color=INK, linespacing=1.25)


def arrow(ax, start, end):
    ax.add_patch(FancyArrowPatch(
        start, end, arrowstyle="-|>", mutation_scale=14,
        linewidth=1.7, color=MUTED, connectionstyle="arc3,rad=0",
    ))


def transfer_schematic():
    fig, ax = plt.subplots(figsize=(9.0, 3.45))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3.45)
    ax.axis("off")

    box(ax, (0.35, 1.35), 2.4, 1.05, PALE_BLUE, NAVY,
        "Normal-state model", "centered, causal; large-$N$ first\nequal flavor $r=2$")
    box(ax, (3.55, 1.35), 2.55, 1.05, PALE_BLUE, NAVY,
        "Pairing eigenproblem", "linear instability with the\nfull phonon polarization")
    box(ax, (7.15, 2.05), 2.45, 0.95, PALE_GREEN, GREEN,
        "Every finite coupling", r"strict ceiling: $\tau_{\rm lin}<\tau_*$")
    box(ax, (7.15, 0.45), 2.45, 0.95, PALE_ORANGE, ORANGE,
        "Strong-coupling limit", r"attainment: $\tau_{\rm lin}\to\tau_*$")

    arrow(ax, (2.78, 1.88), (3.46, 1.88))
    arrow(ax, (6.13, 2.02), (7.07, 2.48))
    arrow(ax, (6.13, 1.70), (7.07, 0.93))
    ax.text(4.82, 2.76, "Theorem 1", ha="center", va="center",
            fontsize=9, weight="bold", color=MUTED)
    fig.tight_layout(pad=0.25)
    save(fig, "transfer_ceiling")


def ceiling_limit():
    set_style()
    x = np.linspace(0.45, 1.55, 500)
    y = x ** -2
    fig, ax = plt.subplots(figsize=(8.5, 4.7))
    ax.fill_between(x, y, 1, where=(x <= 1), color=PALE_BLUE, alpha=0.9,
                    interpolate=True, label="Limit above threshold")
    ax.fill_between(x, y, 1, where=(x >= 1), color=PALE_GREEN, alpha=0.75,
                    interpolate=True, label="Limit below threshold")
    ax.plot(x, y, color=BLUE, linewidth=2.8,
            label=r"Exact strong-coupling limit: $x^{-2}$")
    ax.axhline(1, color=ORANGE, linewidth=1.7, linestyle=(0, (5, 3)),
               label="Pairing threshold (unit eigenvalue)")
    ax.axvline(1, color=INK, linewidth=1.15, linestyle=(0, (2, 3)), alpha=0.75)
    ax.scatter([1], [1], s=48, color=ORANGE, edgecolor="white", linewidth=0.8,
               zorder=4)
    ax.annotate(r"ceiling: $x=1$", xy=(1, 1), xytext=(1.12, 1.75),
                arrowprops={"arrowstyle": "->", "color": MUTED, "lw": 1.0},
                fontsize=9, color=INK)
    ax.set_xlim(0.45, 1.55)
    ax.set_ylim(0, 5.1)
    ax.set_xlabel(r"Normalized temperature, $x=\tau/\tau_*$", labelpad=8)
    ax.set_ylabel(r"Spectral top of the limiting operator, $\sup\mathrm{spec}\,S_\infty$",
                  labelpad=8)
    ax.set_title(r"Equal-flavor strong-coupling comparison ($r=2$)",
                 loc="left", fontsize=12, weight="bold", pad=12)
    ax.set_xticks([0.5, 0.75, 1.0, 1.25, 1.5],
                  ["0.50", "0.75", "1.00", "1.25", "1.50"])
    ax.set_yticks([0, 1, 2, 3, 4, 5])
    ax.grid(axis="y", color="#D9E0E5", linewidth=0.8)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#AAB2B9")
    ax.spines["bottom"].set_color("#AAB2B9")
    ax.legend(loc="upper right", frameon=True, framealpha=0.96,
              edgecolor="#D9E0E5", fontsize=9.5)
    fig.tight_layout(pad=1.1)
    save(fig, "ceiling_limit")


def main():
    set_style()
    transfer_schematic()
    ceiling_limit()


if __name__ == "__main__":
    main()
