"""Circuit diagrams for Lesson 8 (lessons/L08.md): parallel circuits, sources in parallel, KCL.

    pip install schemdraw
    python tools/plots/l08_circuits.py      # writes assets/img/l08/*.svg

Each diagram is one method of L08Circuits. Currents are conventional (from + round to −).
"""
import pathlib

import schemdraw
import schemdraw.elements as elm

schemdraw.use("svg")

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "img" / "l08"


class L08Circuits:
    """Shared style; every public method draws and saves one SVG."""

    INK = "#22201b"
    RED = "#b3261e"

    def __init__(self, out=OUT):
        self.out = out
        self.out.mkdir(parents=True, exist_ok=True)

    def _drawing(self):
        return schemdraw.Drawing(show=False, color=self.INK, fontsize=15, lw=1.5, unit=3)

    def _save(self, d, name):
        path = self.out / f"{name}.svg"
        d.save(str(path), transparent=True)
        print("wrote", path.relative_to(ROOT))

    def _branches(self, d, top_y, bot_y, x0, names, currents, step=3):
        """Vertical resistor branches between a top rail and a bottom rail, with a current arrow on each."""
        for i, (name, cur) in enumerate(zip(names, currents)):
            x = x0 + step * i
            r = d.add(elm.Resistor().at((x, top_y)).down().to((x, bot_y)).label(name, loc="bottom"))
            if cur:
                d.add(elm.CurrentLabelInline(direction="in", ofst=-0.9).at(r).label(cur, loc="top").color(self.RED))

    def parallel(self):
        """E across R1 and R2 between nodes A and B; I_T splits into I1 and I2."""
        d = self._drawing()
        bat = d.add(elm.BatteryCell().up(6).label("E", ofst=0.3))
        w = d.add(elm.Line().right(3))
        d.add(elm.CurrentLabelInline(direction="in").at(w).label("$I_T$", loc="top").color(self.RED))
        d.add(elm.Dot().label("A", loc="top"))
        d.add(elm.Line().right(3))
        top_y = d.here[1]
        bot_y = bat.start[1]
        self._branches(d, top_y, bot_y, 3, ("R₁", "R₂"), ("$I_1$", "$I_2$"))
        d.add(elm.Dot().at((3, bot_y)).label("B", loc="bottom", ofst=0.25))
        d.add(elm.Line().at((6, bot_y)).left().to(bat.start))
        self._save(d, "parallel")

    def kcl_circuit(self):
        """Slide 117: branch currents 5 mA and 12 mA; 17 mA into node A and out of node B."""
        d = self._drawing()
        bat = d.add(elm.BatteryCell().up(6).label("E", ofst=0.3))
        w = d.add(elm.Line().right(3))
        d.add(elm.CurrentLabelInline(direction="in").at(w).label("17 mA", loc="top").color(self.RED))
        d.add(elm.Dot().label("A", loc="top"))
        d.add(elm.Line().right(3))
        top_y, bot_y = d.here[1], bat.start[1]
        self._branches(d, top_y, bot_y, 3, ("R₁", "R₂"), ("5 mA", "12 mA"))
        d.add(elm.Dot().at((3, bot_y)).label("B", loc="bottom", ofst=0.25))
        w2 = d.add(elm.Line().at((3, bot_y)).left().to(bat.start))
        d.add(elm.CurrentLabelInline(direction="out", start=False).at(w2).label("17 mA", loc="bottom").color(self.RED))
        d.add(elm.Line().at((3, bot_y)).right(3))
        self._save(d, "kcl-circuit")

    def kcl_node(self):
        """Slide 118: 75 mA in; 30 mA, I2 and 20 mA out of one junction."""
        d = self._drawing()
        n = (0, 0)
        d.add(elm.Dot(radius=0.18).at(n))
        d.add(elm.Arrow().at((-4, 0)).to((-0.25, 0)).label("$I_T$ = 75 mA", loc="top").color(self.RED))
        d.add(elm.Arrow().at((0.2, 0.2)).to((3, 2.6)).label("$I_1$ = 30 mA", loc="top").color(self.RED))
        d.add(elm.Arrow().at((0.25, 0)).to((4, 0)).label("$I_2$ = ?", loc="top").color(self.RED))
        d.add(elm.Arrow().at((0.2, -0.2)).to((3, -2.6)).label("$I_3$ = 20 mA", loc="bottom").color(self.RED))
        self._save(d, "kcl-node")

    def batteries_parallel(self):
        """Two identical 12 V batteries in parallel feeding a 6 Ω load: 2 A total, 1 A from each."""
        d = self._drawing()
        b1 = d.add(elm.BatteryCell().up(6).label("12 V", ofst=0.3))
        w1 = d.add(elm.Line().right(3))
        d.add(elm.CurrentLabelInline(direction="in").at(w1).label("1 A", loc="top").color(self.RED))
        d.add(elm.Dot())
        d.add(elm.BatteryCell().at((3, b1.start[1])).up(6).label("12 V", ofst=0.3))
        w2 = d.add(elm.Line().at((3, b1.end[1])).right(3))
        d.add(elm.CurrentLabelInline(direction="in").at(w2).label("2 A", loc="top").color(self.RED))
        d.add(elm.Resistor().down(6).label("6 Ω", loc="bottom"))
        d.add(elm.Line().left().to((3, b1.start[1])))
        d.add(elm.Dot())
        d.add(elm.Line().left().to(b1.start))
        self._save(d, "batteries-parallel")

    def current_sources_parallel(self):
        """Current sources of 2 A and 3 A aiding and 1 A opposing, in parallel with 10 Ω: 4 A, 40 V."""
        d = self._drawing()
        s1 = d.add(elm.SourceI().up(6).label("2 A", ofst=0.3))
        d.add(elm.Line().right(3))
        top_y, bot_y = d.here[1], s1.start[1]
        d.add(elm.SourceI().at((3, bot_y)).up(6).label("3 A", loc="bottom", ofst=0.3))
        d.add(elm.SourceI().at((6, top_y)).down(6).label("1 A", loc="bottom", ofst=0.3))
        d.add(elm.Resistor().at((9, top_y)).down(6).label("10 Ω", loc="bottom"))
        d.add(elm.Line().at((3, top_y)).right(6))
        d.add(elm.Line().at((9, bot_y)).left().to(s1.start))
        for x in (3, 6):
            d.add(elm.Dot().at((x, top_y)))
            d.add(elm.Dot().at((x, bot_y)))
        self._save(d, "current-sources-parallel")

    def series_parallel(self):
        """The worked example: 24 V, R1 = 100 Ω in series with R2 = 300 Ω ∥ R3 = 600 Ω."""
        d = self._drawing()
        bat = d.add(elm.BatteryCell().up(6).label("24 V", ofst=0.3))
        d.add(elm.Resistor().right().label("R₁ = 100 Ω"))
        d.add(elm.Dot())
        top_y, bot_y = d.here[1], bat.start[1]
        x0 = d.here[0]
        d.add(elm.Line().right(3))
        self._branches(d, top_y, bot_y, x0, ("R₂ = 300 Ω", "R₃ = 600 Ω"), ("$I_2$", "$I_3$"))
        d.add(elm.Dot().at((x0, bot_y)))
        d.add(elm.Line().at((x0 + 3, bot_y)).left().to(bat.start))
        self._save(d, "series-parallel")

    def all(self):
        for name in ("parallel", "kcl_circuit", "kcl_node", "batteries_parallel",
                     "current_sources_parallel", "series_parallel"):
            getattr(self, name)()


if __name__ == "__main__":
    L08Circuits().all()
