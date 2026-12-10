"""Circuit diagrams for Lesson 15 (lessons/L15.md).

    pip install schemdraw
    python tools/plots/l15_circuits.py      # writes assets/img/l15/*.svg
"""
import pathlib

import schemdraw
import schemdraw.elements as elm

schemdraw.use("svg")

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "img" / "l15"


class L15Circuits:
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
        bat = d.add(elm.BatteryCell().up().label("100 V", ofst=0.3))
        d.add(elm.Capacitor().right().label("C₁ = 10 μF"))
        d.add(elm.Capacitor().down().label("C₂ = 40 μF", loc="bottom"))
        d.add(elm.Line().left().to(bat.start))
        self._save(d, "cap-series")

    def parallel(self):
        d = self._drawing()
        bat = d.add(elm.BatteryCell().up().label("E", ofst=0.3))
        for i, name in enumerate(("C₁ = 330 μF", "C₂ = 220 μF")):
            d.add(elm.Line().right(3).at((3 * i, bat.end[1])))
            d.add(elm.Capacitor().down().label(name, loc="bottom"))
            d.add(elm.Line().left(3))
        self._save(d, "cap-parallel")

    def ac(self):
        d = self._drawing()
        src = d.add(elm.SourceSin().up().label("110 V\n60 Hz", ofst=0.3))
        d.add(elm.MeterA().right())
        d.add(elm.Capacitor().down().label("80 μF", loc="bottom"))
        d.add(elm.Line().left().to(src.start))
        self._save(d, "cap-ac")


if __name__ == "__main__":
    c = L15Circuits(); c.series(); c.parallel(); c.ac()
