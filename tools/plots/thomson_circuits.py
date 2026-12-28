"""Circuit diagrams for the extra on Thomson's principle (deep/em-thomson.md).

    pip install schemdraw
    python tools/plots/thomson_circuits.py      # writes assets/img/em/thomson-*.svg

The labels are only symbols and values, so the Greek and the English page share the same files.
The plot of the heat (thomson-split.svg) is made by em_plots.py.
"""
import schemdraw.elements as elm

from l08_circuits import L08Circuits, ROOT


class ThomsonCircuits(L08Circuits):
    """Same style as the Lesson 8 circuits."""

    def __init__(self):
        super().__init__(ROOT / "assets" / "img" / "em")

    def _lead(self, d, a, b, text, start=True):
        w = d.add(elm.Line().endpoints(a, b))
        d.add(elm.CurrentLabelInline(direction="in" if start else "out", start=start).at(w).label(text, loc="top").color(self.RED))

    def branches(self):
        d = self._drawing()
        self._lead(d, (0, 4), (3, 4), "4 A")
        d.add(elm.Line().endpoints((3, 4), (6.5, 4)))
        self._branches(d, 4, 0, 3, ("R₁ = 1 Ω", "R₂ = 3 Ω"), ("$I_1$", "$I_2$"), step=3.5)
        d.add(elm.Line().endpoints((6.5, 0), (3, 0)))
        self._lead(d, (3, 0), (0, 0), "4 A")
        d.add(elm.Dot().at((3, 4)).label("A", loc="top"))
        d.add(elm.Dot().at((3, 0)).label("B", loc="bottom"))
        self._save(d, "thomson-branches")

    def bridge(self):
        d = self._drawing()
        A, C, D, B = (0, 0), (4, 3), (4, -3), (8, 0)
        self._lead(d, (-2.5, 0), A, "1 A")
        self._lead(d, B, (10.5, 0), "1 A", start=False)
        d.add(elm.Resistor().endpoints(A, C).label("R₁ = 100 Ω", loc="top"))
        d.add(elm.Resistor().endpoints(A, D).label("R₂ = 200 Ω", loc="bottom"))
        d.add(elm.Resistor().endpoints(C, B).label("R₃ = 300 Ω", loc="top"))
        d.add(elm.Resistor().endpoints(D, B).label("R₄ = 100 Ω", loc="bottom"))
        d.add(elm.Resistor().endpoints(C, D).label("R₅ = 50 Ω", loc="bottom"))
        for pt, name, loc in ((A, "A", "top"), (C, "C", "top"), (D, "D", "bottom"), (B, "B", "top")):
            d.add(elm.Dot().at(pt).label(name, loc=loc))
        self._save(d, "thomson-bridge")


if __name__ == "__main__":
    c = ThomsonCircuits()
    c.branches()
    c.bridge()
