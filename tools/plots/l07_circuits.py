"""Circuit diagrams for Lesson 7 (lessons/L07.md).

    pip install schemdraw
    python tools/plots/l07_circuits.py      # writes assets/img/l07/*.svg
"""
import pathlib

import schemdraw
import schemdraw.elements as elm

schemdraw.use("svg")

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "img" / "l07"


class L07Circuits:
    """Shared style; every public method draws and saves one SVG."""

    INK = "#22201b"

    def __init__(self, out=OUT):
        self.out = out
        self.out.mkdir(parents=True, exist_ok=True)

    def _drawing(self):
        return schemdraw.Drawing(show=False, color=self.INK, fontsize=15, lw=1.5, unit=2.6)

    def _save(self, d, name):
        path = self.out / f"{name}.svg"
        d.save(str(path), transparent=True)
        print("wrote", path.relative_to(ROOT))

    def loaded_divider(self):
        """Divider R3-R2-R1 with three loads at taps C, B, A; R1 carries only the bleeder current."""
        d = self._drawing()
        bat = d.add(elm.BatteryCell().up(7.8).label("E", ofst=0.3))
        d.add(elm.Line().right(2.5))
        c = d.here
        d.add(elm.Dot().label("C", loc="top"))
        d.add(elm.Resistor().down().label("$R_3$\n$I_B + I_1 + I_2$", loc="bottom"))
        b = d.here
        d.add(elm.Dot().label("B", loc="left"))
        d.add(elm.Resistor().down().label("$R_2$\n$I_B + I_1$", loc="bottom"))
        a = d.here
        d.add(elm.Dot().label("A", loc="left"))
        d.add(elm.Resistor().down().label("$R_1$\n$I_B$ (bleeder)", loc="bottom"))
        g = d.here
        d.add(elm.Dot())
        d.add(elm.Line().left().to(bat.start))
        d.add(elm.Ground().at(g))
        # loads: each from its tap across to its own column, then down to the common line
        for i, (tap, name) in enumerate(((a, "Load 1\n$I_1$"), (b, "Load 2\n$I_2$"), (c, "Load 3\n$I_3$"))):
            x = g[0] + 3.2 + 2.6 * i
            d.add(elm.Line().at(tap).right().to((x, tap[1])))
            d.add(elm.Resistor().down().to((x, g[1])).label(name, loc="bottom"))
        d.add(elm.Line().at(g).right().to((g[0] + 3.2 + 2.6 * 2, g[1])))
        self._save(d, "loaded-divider")


if __name__ == "__main__":
    L07Circuits().loaded_divider()
