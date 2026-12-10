"""Figures for Lesson 17 (lessons/L17.md): electromagnet circuit and a hysteresis loop.

    pip install schemdraw matplotlib numpy
    python tools/plots/l17_figures.py      # writes assets/img/l17/*.svg
"""
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import schemdraw
import schemdraw.elements as elm

schemdraw.use("svg")

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "img" / "l17"


class L17Figures:
    """Shared style; every public method draws and saves one SVG."""

    INK = "#22201b"

    def __init__(self, out=OUT):
        self.out = out
        self.out.mkdir(parents=True, exist_ok=True)

    def electromagnet(self):
        """Battery, switch and a coil wound on an iron core (relay-style electromagnet)."""
        d = schemdraw.Drawing(show=False, color=self.INK, fontsize=15, lw=1.5, unit=3)
        bat = d.add(elm.BatteryCell().up().label("E", ofst=0.3))
        d.add(elm.Switch().right().label("S"))
        d.add(elm.Resistor().right().label("R (limits I)"))
        d.add(elm.Inductor2(loops=5).down().label("coil\nN turns", loc="bottom"))
        d.add(elm.Line().left().to(bat.start))
        path = self.out / "electromagnet.svg"
        d.save(str(path), transparent=True)
        print("wrote", path.relative_to(ROOT))

    def hysteresis(self):
        """A smooth B–H loop with the points A–E of slides 41–43."""
        H = np.linspace(-1, 1, 400)
        hc, w, bs = 0.25, 0.18, 1.0
        upper = bs * np.tanh((H + hc) / w)   # coming down from +saturation
        lower = bs * np.tanh((H - hc) / w)   # going up from -saturation
        virgin = bs * np.tanh(np.linspace(0, 1, 200) / 0.3) * 0.97
        fig, ax = plt.subplots(figsize=(5.2, 4.2))
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.spines["left"].set_position("zero"); ax.spines["bottom"].set_position("zero")
        ax.plot(H, upper, color=self.INK, lw=1.8)
        ax.plot(H, lower, color=self.INK, lw=1.8)
        ax.plot(np.linspace(0, 1, 200), virgin, color=self.INK, lw=1.2, ls="--")
        br = bs * np.tanh(hc / w)
        pts = {"A": (1, upper[-1]), "B": (0, br), "C": (-hc, 0), "D": (-1, lower[0]), "E": (0, -br)}
        off = {"A": (0.03, 0.05), "B": (-0.12, 0.05), "C": (-0.1, 0.06), "D": (-0.1, -0.12), "E": (0.04, -0.12)}
        for k, (x, y) in pts.items():
            ax.plot(x, y, "o", color="#b3261e", ms=5)
            ax.text(x + off[k][0], y + off[k][1], k, color="#b3261e", fontsize=12, weight="bold")
        ax.set_xticks([]); ax.set_yticks([])
        ax.text(1.02, -0.08, "H", fontsize=13); ax.text(0.03, 1.08, "B", fontsize=13)
        ax.set_xlim(-1.15, 1.15); ax.set_ylim(-1.2, 1.2)
        path = self.out / "hysteresis.svg"
        fig.savefig(path, transparent=True, bbox_inches="tight")
        print("wrote", path.relative_to(ROOT))


if __name__ == "__main__":
    f = L17Figures(); f.electromagnet(); f.hysteresis()
