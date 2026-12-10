"""Circuit diagrams for Lesson 11 (lessons/L11.md).

    pip install schemdraw
    python tools/plots/l11_circuits.py      # writes assets/img/l11/*.svg
"""
import pathlib

import schemdraw
import schemdraw.elements as elm

schemdraw.use("svg")

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "img" / "l11"


class L11Circuits:
    """Shared style; every public method draws and saves one SVG."""

    INK = "#22201b"

    def __init__(self, out=OUT):
        self.out = out
        self.out.mkdir(parents=True, exist_ok=True)

    def _drawing(self):
        return schemdraw.Drawing(show=False, color=self.INK, fontsize=15, lw=1.5, unit=3)

    def _save(self, d, name):
        path = self.out / f"{name}.svg"
        d.save(str(path), transparent=True)
        print("wrote", path.relative_to(ROOT))

    def series(self):
        d = self._drawing()
        bat = d.add(elm.BatteryCell().up().label("24 V", ofst=0.3))
        d.add(elm.Resistor().right().label("4 Ω"))
        d.add(elm.Resistor().down().label("8 Ω", loc="bottom"))
        d.add(elm.Line().left().to(bat.start))
        self._save(d, "power-series")

    def parallel(self):
        d = self._drawing()
        bat = d.add(elm.BatteryCell().up().label("24 V", ofst=0.3))
        for i, name in enumerate(("12 Ω", "6 Ω")):
            d.add(elm.Line().right(2.5).at((2.5 * i, bat.end[1])))
            d.add(elm.Resistor().down().label(name, loc="bottom"))
            d.add(elm.Line().left(2.5))
        self._save(d, "power-parallel")


if __name__ == "__main__":
    c = L11Circuits(); c.series(); c.parallel()
