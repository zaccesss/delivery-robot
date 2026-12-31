"""One look for every chart. Shapes and line styles differ too, never colour alone."""

from pathlib import Path

import matplotlib.pyplot as plt

BLUE, ORANGE, GREEN, RED, GREY = "#1f5fa8", "#c2550a", "#2a7d2e", "#b3202a", "#444444"
IMAGES = Path(__file__).resolve().parent.parent / "images"

plt.rcParams.update({
    "font.size": 13, "axes.titlesize": 15, "axes.titlelocation": "left",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "axes.axisbelow": True, "grid.color": "#dddddd",
    "lines.linewidth": 2.2, "figure.facecolor": "white", "legend.frameon": False,
})


def finish(name):
    """Saves the chart for the README, then shows it in the notebook."""
    plt.tight_layout()
    plt.savefig(IMAGES / f"{name}.png", dpi=160)
    plt.show()
