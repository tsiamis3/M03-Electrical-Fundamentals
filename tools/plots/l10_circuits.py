"""Circuit diagrams for Lesson 10 (lessons/L10.md and deep/L10.md).

    pip install schemdraw
    python tools/plots/l10_circuits.py      # writes assets/img/l10/*.svg
"""
import pathlib

import schemdraw
import schemdraw.elements as elm

schemdraw.use("svg")

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "img" / "l10"


class L10Circuits:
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

    def rheostat(self):
        """Rheostat in series with a fixed resistance: moving the slider changes the current."""
        d = self._drawing()
        bat = d.add(elm.BatteryCell().up().label("E", ofst=0.3))
        d.add(elm.ResistorVar().right().label("rheostat"))
        d.add(elm.Resistor().down().label("R (load)", loc="bottom"))
        d.add(elm.MeterA().left().to(bat.start))
        self._save(d, "rheostat")

    def pot_divider(self):
        """Source across the whole track (1–3); the load sits between the wiper (2) and terminal 3."""
        d = self._drawing()
        bat = d.add(elm.BatteryCell().up(6).label("E", ofst=0.3))
        d.add(elm.Line().right(3))
        top = d.here
        d.add(elm.Dot().label("1", loc="left"))
        pot = d.add(elm.Potentiometer().down(6).reverse())
        d.add(elm.Dot().label("3", loc="left"))
        d.add(elm.Line().left().to(bat.start))
        d.add(elm.Line().at(pot.tap).right(1.2).label("2", loc="bottom", ofst=0.15))
        d.add(elm.Line().right(1.3))
        d.add(elm.Resistor().down().to((d.here[0], pot.end[1])).label("Load", loc="bottom"))
        d.add(elm.Line().left().to(pot.end))
        self._save(d, "pot-divider")

    def bridge(self):
        """Wheatstone bridge: R1, R2 on the left (A-D-C), R3, Rx on the right (A-B-C), meter between D and B."""
        d = self._drawing()
        A, D, B, C = (0, 0), (-3, -3), (3, -3), (0, -6)
        d.add(elm.Resistor().endpoints(A, D).label("R₁", loc="top"))
        d.add(elm.Resistor().endpoints(D, C).label("R₂", loc="top"))
        d.add(elm.Resistor().endpoints(A, B).label("R₃", loc="bottom"))
        d.add(elm.Resistor().endpoints(B, C).label("Rₓ", loc="bottom"))
        d.add(elm.MeterV().endpoints(D, B).label("$V_G$", loc="top"))
        for pt, name, loc in ((A, "A", "right"), (D, "D", "left"), (B, "B", "right"), (C, "C", "right")):
            d.add(elm.Dot().at(pt).label(name, loc=loc))
        # supply: A over the top, down the left side, back in under C
        d.add(elm.Line().at(A).up(1.5))
        d.add(elm.Line().left().to((-6, 1.5)))
        d.add(elm.Line().down().to((-6, -1.5)))
        d.add(elm.BatteryCell().down().to((-6, -4.5)).label("E", ofst=0.3))
        d.add(elm.Line().down().to((-6, -7.5)))
        d.add(elm.Line().right().to((0, -7.5)))
        d.add(elm.Line().up().to(C))
        self._save(d, "bridge")

    def all(self):
        for name in ("rheostat", "pot_divider", "bridge"):
            getattr(self, name)()




class RheostatPotFigure(L10Circuits):
    """Rheostat and potentiometer side by side, each drawn as a track with its wiper and numbered terminals."""

    def draw(self):
        d = self._drawing()
        # --- rheostat: track A–C, wiper B; only A and B are used ---
        d.add(elm.Label().at((1.5, 4.4)).label("Rheostat", fontsize=17))
        d.add(elm.Label().at((1.5, 3.7)).label("2 terminals used", fontsize=13))
        rh = d.add(elm.Potentiometer().at((0, 0)).right(3))
        d.add(elm.Line().at(rh.start).left(1.2))
        d.add(elm.Dot(open=True).label("A", loc="left"))
        d.add(elm.Line().at(rh.end).right(1.2))
        d.add(elm.Dot(open=True).label("C (not used)", loc="right"))
        d.add(elm.Line().at(rh.tap).up(1.2))
        d.add(elm.Dot(open=True).label("B (wiper)", loc="top"))
        d.add(elm.Label().at((1.5, -1.7)).label("R between A and B\nchanges with the wiper", fontsize=13))
        d.add(elm.ResistorVar().at((-0.2, -3.6)).right(3.4).label("symbol", loc="bottom", fontsize=12, ofst=0.5))
        # --- potentiometer: track 1–3, wiper 2; all three are used ---
        x0 = 9
        d.add(elm.Label().at((x0 + 1.5, 4.4)).label("Potentiometer", fontsize=17))
        d.add(elm.Label().at((x0 + 1.5, 3.7)).label("3 terminals used", fontsize=13))
        pt = d.add(elm.Potentiometer().at((x0, 0)).right(3))
        d.add(elm.Line().at(pt.start).left(1.2))
        d.add(elm.Dot(open=True).label("1", loc="left"))
        d.add(elm.Line().at(pt.end).right(1.2))
        d.add(elm.Dot(open=True).label("3", loc="right"))
        d.add(elm.Line().at(pt.tap).up(1.2))
        d.add(elm.Dot(open=True).label("2 (wiper)", loc="top"))
        d.add(elm.Label().at((x0 + 1.5, -1.7)).label("source across 1–3,\noutput between 2 and 3", fontsize=13))
        d.add(elm.Potentiometer().at((x0 - 0.2, -3.6)).right(3.4).label("symbol", loc="bottom", fontsize=12, ofst=0.5))
        self._save(d, "rheostat-vs-pot")


if __name__ == "__main__":
    L10Circuits().all()
    RheostatPotFigure().draw()
