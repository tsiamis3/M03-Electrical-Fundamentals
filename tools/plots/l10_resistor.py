"""Fixed-resistor figures for Lesson 10 (lessons/L10.md): symbols and a colour-coded resistor.

    pip install schemdraw matplotlib
    python tools/plots/l10_resistor.py      # writes assets/img/l10/resistor-*.svg
"""
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
import schemdraw
import schemdraw.elements as elm

schemdraw.use("svg")

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "img" / "l10"

COLOURS = {"black": "#111111", "brown": "#7b4a1e", "red": "#d32f2f", "orange": "#f57c00", "yellow": "#fbc02d",
           "green": "#388e3c", "blue": "#1976d2", "violet": "#7b1fa2", "grey": "#9e9e9e", "white": "#fafafa",
           "gold": "#c9a227", "silver": "#b0b0b0"}


class ResistorFigures:
    """Shared style; every public method draws and saves one SVG."""

    INK = "#22201b"

    def __init__(self, out=OUT):
        self.out = out
        self.out.mkdir(parents=True, exist_ok=True)

    def symbols(self):
        """The two schematic symbols of a fixed resistor: zigzag (US) and rectangle (IEC)."""
        d = schemdraw.Drawing(show=False, color=self.INK, fontsize=14, lw=1.5, unit=3)
        d.add(elm.Resistor().right().label("zigzag (US, FAA)", loc="bottom", ofst=0.4))
        d.move(dx=2.5, dy=0)
        d.add(elm.ResistorIEC().right().label("rectangle (IEC, Europe)", loc="bottom", ofst=0.4))
        path = self.out / "resistor-symbols.svg"
        d.save(str(path), transparent=True)
        print("wrote", path.relative_to(ROOT))

    def colour_code(self, bands=("yellow", "violet", "red", "gold"),
                    notes=("1st digit: 4", "2nd digit: 7", "× 100", "± 5 %"),
                    name="resistor-4k7"):
        """A 4-band resistor with each band explained underneath."""
        fig, ax = plt.subplots(figsize=(7.0, 2.8))
        ax.plot([0, 2.2], [0, 0], color="#8a8a8a", lw=3, solid_capstyle="round")
        ax.plot([7.8, 10], [0, 0], color="#8a8a8a", lw=3, solid_capstyle="round")
        ax.add_patch(FancyBboxPatch((2.2, -0.7), 5.6, 1.4, boxstyle="round,pad=0,rounding_size=0.6",
                                    fc="#e8d3a9", ec=self.INK, lw=1))
        xs = (3.0, 3.7, 4.4, 6.9)               # gap before the tolerance band
        for x, c in zip(xs, bands):
            ax.add_patch(Rectangle((x - 0.2, -0.7), 0.4, 1.4, fc=COLOURS[c], ec=self.INK, lw=0.6))
        label_x = (0.9, 3.5, 6.3, 9.0)
        for x, lx, c, t in zip(xs, label_x, bands, notes):
            ax.annotate(f"{c}\n{t}", xy=(x, -0.75), xytext=(lx, -2.3), ha="center", va="top", fontsize=10,
                        color=self.INK, arrowprops=dict(arrowstyle="-", color=self.INK, lw=0.8))
        ax.annotate("read from this end", xy=(2.4, 0.75), xytext=(1.0, 1.7), fontsize=10, color="#b3261e",
                    arrowprops=dict(arrowstyle="->", color="#b3261e", lw=1))
        ax.set_xlim(-0.6, 10.4); ax.set_ylim(-3.9, 2.2); ax.set_aspect("equal"); ax.axis("off")
        path = self.out / f"{name}.svg"
        fig.savefig(path, transparent=True, bbox_inches="tight")
        plt.close(fig)
        print("wrote", path.relative_to(ROOT))


if __name__ == "__main__":
    f = ResistorFigures(); f.symbols(); f.colour_code()
