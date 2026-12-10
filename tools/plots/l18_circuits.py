"""Circuit diagrams for Lesson 18 (lessons/L18.md).

    pip install schemdraw
    python tools/plots/l18_circuits.py      # writes assets/img/l18/*.svg
"""
import pathlib

import schemdraw
import schemdraw.elements as elm

schemdraw.use("svg")

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "img" / "l18"


class L18Circuits:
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

    def rl(self):
        d = self._drawing()
        bat = d.add(elm.BatteryCell().up().label("E", ofst=0.3))
        d.add(elm.Switch().right().label("S"))
        d.add(elm.Resistor().right().label("R"))
        d.add(elm.Inductor2(loops=4).down().label("L", loc="bottom"))
        d.add(elm.Line().left().to(bat.start))
        self._save(d, "rl")

    def ac(self):
        d = self._drawing()
        src = d.add(elm.SourceSin().up().label("110 V\n60 Hz", ofst=0.3))
        d.add(elm.MeterA().right())
        d.add(elm.Inductor2(loops=4).down().label("0.146 H", loc="bottom"))
        d.add(elm.Line().left().to(src.start))
        self._save(d, "l-ac")

    def mutual(self):
        """Primary circuit with a switch; secondary coil with a meter, coupled by M."""
        d = self._drawing()
        t = d.add(elm.Transformer(t1=4, t2=4).label("M", loc="top"))
        d.add(elm.Line().at(t.p1).left(1.5))
        d.add(elm.Switch().down(1.6).label("S", loc="bottom"))
        d.add(elm.BatteryCell().down(1.6).label("E", loc="bottom"))
        d.add(elm.Line().right().to((t.p2[0], d.here[1])))
        d.add(elm.Line().up().to(t.p2))
        d.add(elm.Line().at(t.s1).right(1.5))
        d.add(elm.MeterV().down().to((d.here[0], t.s2[1])).label("secondary", loc="bottom"))
        d.add(elm.Line().left().to(t.s2))
        d.add(elm.Label().at((t.p1[0] - 0.3, t.p1[1] + 0.9)).label("primary"))
        self._save(d, "mutual")


if __name__ == "__main__":
    c = L18Circuits(); c.rl(); c.ac(); c.mutual()
