"""AWG cross-sections drawn to scale for Lesson 9 (lessons/L09.md).

    pip install matplotlib
    python tools/plots/l09_awg.py      # writes assets/img/l09/awg-scale.svg
"""
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "img" / "l09"


class AwgFigure:
    """Copper cross-sections of common AWG sizes, all at the same scale."""

    INK = "#22201b"
    COPPER = "#c8743a"
    SIZES = (22, 20, 16, 12, 10, 4, 0)

    @staticmethod
    def diameter_mm(n):
        """AWG definition (ASTM B258): d = 0.005 in × 92^((36 − n)/39); AWG 0 is n = 0."""
        return 0.005 * 92 ** ((36 - n) / 39) * 25.4

    def draw(self, out=OUT):
        out.mkdir(parents=True, exist_ok=True)
        fig, ax = plt.subplots(figsize=(7.2, 2.4))
        x = 0.0
        for n in self.SIZES:
            d = self.diameter_mm(n)
            slot = max(d, 6.0)
            x += slot / 2
            ax.add_patch(Circle((x, 0), d / 2, color=self.COPPER, ec=self.INK, lw=0.8))
            ax.text(x, -5.6, f"AWG {n}", ha="center", fontsize=10, color=self.INK)
            ax.text(x, -7.2, f"{d:.1f} mm", ha="center", fontsize=9, color=self.INK)
            x += slot / 2 + 1.0
        ax.set_xlim(-1, x - 1)
        ax.set_ylim(-8, 4.8)
        ax.set_aspect("equal")
        ax.axis("off")
        path = out / "awg-scale.svg"
        fig.savefig(path, transparent=True, bbox_inches="tight")
        print("wrote", path.relative_to(ROOT))


if __name__ == "__main__":
    AwgFigure().draw()
