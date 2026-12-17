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

    def board_series(self):
        """Board problem: 28 V with 2, 3 and 9 ohm in series."""
        d = self._drawing()
        bat = d.add(elm.BatteryCell().up().label("28 V", ofst=0.3))
        d.add(elm.Resistor().right().label("R₁ = 2 Ω"))
        d.add(elm.Resistor().right().label("R₂ = 3 Ω"))
        d.add(elm.Resistor().down().label("R₃ = 9 Ω", loc="bottom"))
        d.add(elm.Line().left().to(bat.start))
        self._save(d, "board-series")

    def board_parallel(self):
        """Board problem: 12 V across 2, 3 and 9 ohm in parallel."""
        d = self._drawing()
        bat = d.add(elm.BatteryCell().up().label("12 V", ofst=0.3))
        for i, name in enumerate(("R₁ = 2 Ω", "R₂ = 3 Ω", "R₃ = 9 Ω")):
            d.add(elm.Line().right(3).at((3 * i, bat.end[1])))
            d.add(elm.Resistor().down().label(name, loc="bottom"))
            d.add(elm.Line().left(3))
        self._save(d, "board-parallel")

    def board_lamps(self):
        """Board problem: a 28 V 20 W and a 28 V 40 W lamp in series on 28 V."""
        d = self._drawing()
        d.config(margin=0.9)  # the lamp label is wider than schemdraw's bounding box
        bat = d.add(elm.BatteryCell().up().label("28 V", ofst=0.3))
        d.add(elm.Lamp().right().label("28 V 20 W"))
        d.add(elm.Lamp().down().label("28 V 40 W", loc="bottom"))
        d.add(elm.Line().left().to(bat.start))
        self._save(d, "board-lamps")


if __name__ == "__main__":
    c = L11Circuits(); c.series(); c.parallel()
    c.board_series(); c.board_parallel(); c.board_lamps()
