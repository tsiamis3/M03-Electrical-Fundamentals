"""Figures for Lesson 14 (lessons/L14.md): RC charging and discharging curves.

    pip install matplotlib numpy
    python tools/plots/l14_figures.py      # writes assets/img/l14/rc-charge.svg and rc-discharge.svg

Time is in units of tau = R C, voltage in % of E (or V0), current in % of E/R (or V0/R),
so the curves hold for any R and C.
"""
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "img" / "l14"


class L14Figures:
    """Shared style; every public method draws and saves one SVG."""

    INK, COPPER, BLUE, GREY = "#22201b", "#b8622b", "#1d5f86", "#8a8577"

    def __init__(self, out=OUT):
        self.out = out
        self.out.mkdir(parents=True, exist_ok=True)
        plt.rcParams.update({
            "font.family": "DejaVu Sans", "font.size": 11, "axes.edgecolor": self.INK, "axes.labelcolor": self.INK,
            "xtick.color": self.INK, "ytick.color": self.INK, "text.color": self.INK, "axes.grid": True,
            "grid.color": "#b9b2a0", "grid.linewidth": 0.5, "grid.alpha": 0.6, "axes.spines.top": False,
            "axes.spines.right": False, "legend.frameon": False, "svg.fonttype": "path",
        })
        self.t = np.linspace(0, 5, 400)

    def _axes(self, ax):
        ax.set_xlim(0, 5.2)
        ax.set_ylim(0, 105)
        ax.set_xticks(range(6), ["0", "1τ", "2τ", "3τ", "4τ", "5τ"])
        ax.set_yticks([0, 20, 37, 63, 80, 100])
        ax.set_xlabel("time")
        ax.set_ylabel("% of the maximum")

    def _save(self, fig, name):
        path = self.out / f"{name}.svg"
        fig.savefig(path, transparent=True, bbox_inches="tight")
        plt.close(fig)
        print("wrote", path.relative_to(ROOT))

    def charge(self):
        """Charging: v_C rises as 1 - e^(-t/tau), i falls as e^(-t/tau); initial tangent reaches E at 1 tau."""
        t = self.t
        fig, ax = plt.subplots(figsize=(6.4, 3.8))
        ax.plot(t, 100 * (1 - np.exp(-t)), color=self.BLUE, lw=2.2, label="capacitor voltage $v_C$  (100 % = E)")
        ax.plot(t, 100 * np.exp(-t), color=self.COPPER, lw=2.2, label="current $i$  (100 % = E/R)")
        ax.plot([0, 1], [0, 100], color=self.GREY, lw=1, ls="--")          # initial slope E/tau
        ax.text(1.05, 98, "initial slope:\nreaches E in 1τ", fontsize=9, color=self.GREY, va="top")
        for n in range(1, 6):
            v = 100 * (1 - np.exp(-n))
            ax.plot(n, v, "o", color=self.BLUE, ms=4)
            ax.annotate(f"{v:.0f} %", (n, v), textcoords="offset points", xytext=(6, -14), ha="left",
                        fontsize=9, color=self.BLUE)
        self._axes(ax)
        ax.legend(loc="center right")
        self._save(fig, "rc-charge")

    def discharge(self):
        """Discharging: v_C and |i| both fall as e^(-t/tau); i flows the other way."""
        t = self.t
        fig, ax = plt.subplots(figsize=(6.4, 3.8))
        ax.plot(t, 100 * np.exp(-t), color=self.BLUE, lw=2.2, label="capacitor voltage $v_C$  (100 % = $V_0$)")
        ax.plot(t, 100 * np.exp(-t), color=self.COPPER, lw=1.6, ls=(0, (6, 4)),
                label="current $|i|$  (100 % = $V_0$/R), reversed")
        for n in range(1, 6):
            v = 100 * np.exp(-n)
            ax.plot(n, v, "o", color=self.BLUE, ms=4)
            ax.annotate(f"{v:.0f} %" if v >= 1 else f"{v:.1f} %", (n, v), textcoords="offset points",
                        xytext=(6, 6), ha="left", fontsize=9, color=self.BLUE)
        self._axes(ax)
        ax.legend(loc="upper right")
        self._save(fig, "rc-discharge")


if __name__ == "__main__":
    figs = L14Figures()
    figs.charge()
    figs.discharge()
