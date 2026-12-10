"""Circuit diagram for Lesson 12 (lessons/L12.md, the in-class problem).

    pip install schemdraw
    python tools/plots/l12_circuits.py      # writes assets/img/l12/*.svg
"""
import pathlib

import schemdraw
import schemdraw.elements as elm

schemdraw.use("svg")

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "img" / "l12"


class L12Circuits:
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

    def combined(self):
        """Battery (EMF + internal r) feeding R1 in series with R2 ∥ R3."""
        d = self._drawing()
        bat = d.add(elm.BatteryCell().up().label("E = 28 V", ofst=0.3))
        d.add(elm.Resistor().up().label("r = 0.4 Ω\n(internal)", ofst=0.3))
        d.add(elm.Line().right(1))
        d.add(elm.Resistor().right().label("R₁ = 1.6 Ω"))
        n = d.here
        d.add(elm.Dot())
        d.add(elm.Resistor().down(6).label("R₂ = 6 Ω", loc="bottom"))
        b = d.here
        d.add(elm.Dot())
        d.add(elm.Line().left().to(bat.start))
        d.add(elm.Line().at(n).right(3))
        d.add(elm.Resistor().down(6).label("R₃ = 3 Ω", loc="bottom"))
        d.add(elm.Line().left().to(b))
        self._save(d, "combined")


if __name__ == "__main__":
    L12Circuits().combined()
