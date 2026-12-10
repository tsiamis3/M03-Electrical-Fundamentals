"""Circuit diagram for Lesson 14 (lessons/L14.md).

    pip install schemdraw
    python tools/plots/l14_circuits.py      # writes assets/img/l14/*.svg
"""
import pathlib

import schemdraw
import schemdraw.elements as elm

schemdraw.use("svg")

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "img" / "l14"


class L14Circuits:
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

    def rc(self):
        """Battery, switch, resistor R and capacitor C in series."""
        d = self._drawing()
        bat = d.add(elm.BatteryCell().up().label("E", ofst=0.3))
        d.add(elm.Switch().right().label("S"))
        d.add(elm.Resistor().right().label("R"))
        d.add(elm.Capacitor().down().label("C", loc="bottom"))
        d.add(elm.Line().left().to(bat.start))
        self._save(d, "rc")


if __name__ == "__main__":
    L14Circuits().rc()
