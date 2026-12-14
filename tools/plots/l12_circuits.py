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




class L12BoardProblems(L12Circuits):
    """The five extra board problems of Lesson 12, one topology each."""

    def p1_three_branches(self):
        """24 V across three branches: 12 Ω; 4 Ω + 4 Ω in series; 24 Ω."""
        d = self._drawing()
        bat = d.add(elm.BatteryCell().up(6).label("24 V", ofst=0.3))
        d.add(elm.Line().right(9))
        top, bot = bat.end[1], bat.start[1]
        d.add(elm.Resistor().at((3, top)).down(6).label("R₁ = 12 Ω", loc="bottom"))
        d.add(elm.Resistor().at((6, top)).down(3).label("R₂ = 4 Ω", loc="bottom"))
        d.add(elm.Resistor().down(3).label("R₃ = 4 Ω", loc="bottom"))
        d.add(elm.Resistor().at((9, top)).down(6).label("R₄ = 24 Ω", loc="bottom"))
        d.add(elm.Line().at((9, bot)).left().to(bat.start))
        for x in (3, 6):
            d.add(elm.Dot().at((x, top))); d.add(elm.Dot().at((x, bot)))
        self._save(d, "p1-three-branches")

    def p2_series_chain(self):
        """28 V: R1 = 2 Ω, then 6 Ω ∥ 12 Ω, then R4 = 1 Ω; ground at the battery negative."""
        d = self._drawing()
        bat = d.add(elm.BatteryCell().up(6).label("28 V", ofst=0.3))
        d.add(elm.Resistor().right().label("R₁ = 2 Ω"))
        d.add(elm.Dot().label("X", loc="top"))
        x0, top = d.here
        d.add(elm.Resistor().at((x0, top)).down(3).label("R₂ = 6 Ω", loc="bottom"))
        d.add(elm.Line().at((x0, top)).right(3))
        d.add(elm.Resistor().down(3).label("R₃ = 12 Ω", loc="bottom"))
        d.add(elm.Line().left(3))
        d.add(elm.Dot().at((x0, top - 3)).label("Y", loc="left"))
        d.add(elm.Resistor().at((x0, top - 3)).down(3).label("R₄ = 1 Ω", loc="bottom"))
        d.add(elm.Line().left().to(bat.start))
        d.add(elm.Ground().at(bat.start))
        self._save(d, "p2-series-chain")

    def p3_ladder(self):
        """30 V: R1 = 5 Ω to node N; R2 = 20 Ω from N to ground; R3 = 5 Ω then R4 = 15 Ω to ground."""
        d = self._drawing()
        bat = d.add(elm.BatteryCell().up(6).label("30 V", ofst=0.3))
        d.add(elm.Resistor().right().label("R₁ = 5 Ω"))
        d.add(elm.Dot().label("N", loc="top"))
        n = d.here
        d.add(elm.Resistor().down(6).label("R₂ = 20 Ω", loc="bottom"))
        d.add(elm.Dot())
        b = d.here
        d.add(elm.Line().left().to(bat.start))
        d.add(elm.Resistor().at(n).right().label("R₃ = 5 Ω"))
        d.add(elm.Resistor().down(6).label("R₄ = 15 Ω", loc="bottom"))
        d.add(elm.Line().left().to(b))
        self._save(d, "p3-ladder")

    def p4_batteries(self):
        """Two 12 V batteries (r = 1 Ω each) in series feeding 10 Ω ∥ 15 Ω."""
        d = self._drawing()
        d.add(elm.BatteryCell().up(2.5).label("12 V", ofst=0.3))
        d.add(elm.Resistor().up(2).label("r = 1 Ω", ofst=0.3))
        d.add(elm.BatteryCell().up(2.5).label("12 V", ofst=0.3))
        d.add(elm.Resistor().up(2).label("r = 1 Ω", ofst=0.3))
        top = d.here
        d.add(elm.Line().right(3))
        d.add(elm.Dot())
        d.add(elm.Resistor().down(9).label("10 Ω", loc="bottom"))
        d.add(elm.Dot())
        d.add(elm.Line().left().to((0, 0)))
        d.add(elm.Line().at((3, top[1])).right(3))
        d.add(elm.Resistor().down(9).label("15 Ω", loc="bottom"))
        d.add(elm.Line().left(3))
        self._save(d, "p4-batteries")

    def p5_bridge(self):
        """Balanced Wheatstone bridge on 12 V: R1 = 100, R2 = 200, R3 = 150, Rx = ?"""
        d = self._drawing()
        A, D, B, C = (0, 0), (-3, -3), (3, -3), (0, -6)
        d.add(elm.Resistor().endpoints(A, D).label("R₁ = 100 Ω", loc="top"))
        d.add(elm.Resistor().endpoints(D, C).label("R₂ = 200 Ω", loc="top"))
        d.add(elm.Resistor().endpoints(A, B).label("R₃ = 150 Ω", loc="bottom"))
        d.add(elm.Resistor().endpoints(B, C).label("Rₓ = ?", loc="bottom"))
        d.add(elm.MeterV().endpoints(D, B).label("0 V", loc="top"))
        for pt, name, loc in ((A, "A", "right"), (D, "D", "left"), (B, "B", "right"), (C, "C", "right")):
            d.add(elm.Dot().at(pt).label(name, loc=loc))
        d.add(elm.Line().at(A).up(1.5))
        d.add(elm.Line().left().to((-6.5, 1.5)))
        d.add(elm.Line().down().to((-6.5, -1.5)))
        d.add(elm.BatteryCell().down().to((-6.5, -4.5)).label("12 V", ofst=0.3))
        d.add(elm.Line().down().to((-6.5, -7.5)))
        d.add(elm.Line().right().to((0, -7.5)))
        d.add(elm.Line().up().to(C))
        self._save(d, "p5-bridge")

    def all(self):
        for name in ("p1_three_branches", "p2_series_chain", "p3_ladder", "p4_batteries", "p5_bridge"):
            getattr(self, name)()


if __name__ == "__main__":
    L12Circuits().combined()
    L12BoardProblems().all()
