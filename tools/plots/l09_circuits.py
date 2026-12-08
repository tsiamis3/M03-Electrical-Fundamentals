"""Circuit diagrams for Lesson 9 (lessons/L09.md and deep/L09.md).

    pip install schemdraw
    python tools/plots/l09_circuits.py      # writes assets/img/l09/*.svg

Each diagram is one method of L09Circuits. To change values or labels, edit the method and run again.
Ink colour on transparent background, like the other figures of the site.
"""
import pathlib

import schemdraw
import schemdraw.elements as elm

schemdraw.use("svg")

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "img" / "l09"


class L09Circuits:
    """Shared style; every public method draws and saves one SVG."""

    INK = "#22201b"

    def __init__(self, out=OUT):
        self.out = out
        self.out.mkdir(parents=True, exist_ok=True)

    def _drawing(self):
        return schemdraw.Drawing(show=False, color=self.INK, fontsize=13, lw=1.4, unit=3)

    def _save(self, d, name):
        path = self.out / f"{name}.svg"
        d.save(str(path), transparent=True)
        print("wrote", path.relative_to(ROOT))

    def ohm(self):
        """Source E, resistor R, ammeter in series, voltmeter across R."""
        d = self._drawing()
        bat = d.add(elm.BatteryCell().up().label("E", ofst=0.3))
        d.add(elm.Line().right(1))
        d.add(elm.MeterA().right())
        d.add(elm.Line().right(1))
        top = d.here
        d.add(elm.Resistor().down().label("R", loc="bottom"))
        bot = d.here
        d.add(elm.Line().left().to(bat.start))
        d.add(elm.Line().at(top).right(2))
        d.add(elm.MeterV().down())
        d.add(elm.Line().left().to(bot))
        self._save(d, "ohm")

    def series(self):
        d = self._drawing()
        bat = d.add(elm.BatteryCell().up().label("E", ofst=0.3))
        d.add(elm.Resistor().right().label("R₁"))
        d.add(elm.Resistor().down().label("R₂", loc="bottom"))
        d.add(elm.Resistor().left().label("R₃").to(bat.start))
        self._save(d, "series")

    def parallel(self):
        d = self._drawing()
        bat = d.add(elm.BatteryCell().up().label("E", ofst=0.3))
        for i, name in enumerate(("R₁", "R₂", "R₃")):
            d.add(elm.Line().right(2.5).at((2.5 * i, bat.end[1])))
            d.add(elm.Resistor().down().label(name, loc="bottom"))
            d.add(elm.Line().left(2.5))
        self._save(d, "parallel")

    def network(self):
        """The series-parallel network of slide 24, drawn as a ladder."""
        d = self._drawing()
        bat = d.add(elm.BatteryCell().up(6).label("E", ofst=0.3))
        d.add(elm.Resistor().right().label("R₁ = 4 Ω"))
        n1 = d.here
        d.add(elm.Dot())
        d.add(elm.Resistor().down().label("R₂ = 4 Ω", loc="bottom"))
        d.add(elm.Resistor().down().label("R₃ = 8 Ω", loc="bottom"))
        b1 = d.here
        d.add(elm.Dot())
        d.add(elm.Line().left().to(bat.start))
        d.add(elm.Resistor().at(n1).right().label("R₄ = 10 Ω"))
        d.add(elm.Dot())
        n2 = d.here
        d.add(elm.Resistor().down(6).label("R₅ = 4 Ω", loc="bottom"))
        b2 = d.here
        d.add(elm.Dot())
        d.add(elm.Line().left().to(b1))
        d.add(elm.Resistor().at(n2).right().label("R₆ = 2 Ω"))
        d.add(elm.Resistor().down(6).label("R₇ = 2 Ω", loc="bottom"))
        d.add(elm.Line().left().to(b2))
        self._save(d, "network")

    def all(self):
        for name in ("ohm", "series", "parallel", "network"):
            getattr(self, name)()


if __name__ == "__main__":
    L09Circuits().all()
