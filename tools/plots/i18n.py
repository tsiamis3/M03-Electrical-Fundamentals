"""English versions of the figures.

The figure scripts write their labels in Greek. Before saving the English copy, translate_figure()
replaces every Greek phrase in every text of the figure (titles, axis labels, legends, annotations)
using the table below. Longer phrases are replaced first, so whole labels win over fragments.
To add a label: put the Greek text and its English translation in EN.
"""
import re

import matplotlib.text

EN = {
    # --- em_plots.py ---
    "(α) κλίση: E = −∇V κάθετο στις ισοδυναμικές": "(a) gradient: E = −∇V perpendicular to the equipotentials",
    "(α) ομοαξονικό: ροή ισχύος |S|": "(a) coaxial cable: power flow |S|",
    "(β) αντιστατικό σύρμα: πλάγια όψη": "(b) resistive wire: side view",
    "(β) απόκλιση: πηγή, ∇·E = ρ/ε₀": "(b) divergence: a source, ∇·E = ρ/ε₀",
    "(γ) στροβιλισμός: ∇×v = 2ω παντού": "(c) curl: ∇×v = 2ω everywhere",
    "(δ) B γύρω από σύρμα: ∇×B = 0, αλλά ∮B·dl ≠ 0": "(d) B around a wire: ∇×B = 0, yet ∮B·dl ≠ 0",
    "A_φ (×100, T·m): και έξω, ως 1/r": "A_φ (×100, T·m): also outside, as 1/r",
    "B (T): μόνο μέσα": "B (T): inside only",
    "E (κατά μήκος)": "E (along the wire)",
    "S = E × B / μ₀ μπαίνει από έξω": "S = E × B / μ₀ enters from outside",
    "TDR: βήμα 1 V σε καλώδιο 50 Ω": "TDR: 1 V step on a 50 Ω cable",
    "μισό-μισό: 16 W": "half and half: 16 W",
    "όλο από την R₁: 16 W": "all through R₁: 16 W",
    "πραγματικό: 12 W": "real: 12 W",
    "ρεύμα I₁ στην R₁ (A)": "current I₁ in R₁ (A)",
    "συνολική θερμότητα P (W)": "total heat P (W)",
    "|J| / |J επιφάνειας|": "|J| / |J at surface|",
    "Ανοξείδωτος χάλυβας": "Stainless steel",
    "Μαλακός χάλυβας (μr≈100)": "Mild steel (μr≈100)",
    "Αλουμίνιο": "Aluminium",
    "Χαλκός": "Copper",
    "αέρας (νόμος Paschen)": "air (Paschen's law)",
    "αλουμίνιο 0,1 mm": "aluminium 0.1 mm",
    "αλουμίνιο 1 mm": "aluminium 1 mm",
    "αλουμίνιο: πυκνότητα ρεύματος": "aluminium: current density",
    "ανοιχτό κύκλωμα (κομμένο) στα 12 m": "open circuit (cut) at 12 m",
    "αποτελεσματικότητα θωράκισης (dB)": "shielding effectiveness (dB)",
    "απόσταση από τον άξονα r (cm)": "distance from the axis r (cm)",
    "απόσταση στο καλώδιο (m) = v · t / 2, με v = 0,7 c": "distance along the cable (m) = v · t / 2, with v = 0.7 c",
    "βάθος από την επιφάνεια (mm)": "depth below the surface (mm)",
    "βάθος διείσδυσης δ = √(2ρ / ωμ)": "skin depth δ = √(2ρ / ωμ)",
    "βάθος διείσδυσης δ (mm)": "skin depth δ (mm)",
    "βραχυκύκλωμα στα 18 m": "short circuit at 18 m",
    "διάγραμμα ισχύος διπόλου (η κεραία είναι κατακόρυφη)": "dipole power pattern (the antenna is vertical)",
    "η ισχύς I²R φτάνει στο σύρμα μέσα από το πεδίο": "the I²R power reaches the wire through the field",
    "ηλεκτρόνια, v": "electrons, v",
    "θωράκιση επίπεδου κύματος: σύνολο (συνεχής), μόνο απορρόφηση (διακεκομμένη)": "plane-wave shielding: total (solid), absorption only (dotted)",
    "ιδανικό σωληνοειδές, 400 Hz, B₀ = 1,5 T, R = 2 cm": "ideal solenoid, 400 Hz, B₀ = 1.5 T, R = 2 cm",
    "ιόντα, −v": "ions, −v",
    "μαλακό υλικό (πυρήνας μετασχηματιστή)": "soft material (transformer core)",
    "περιοχή NDT δινορρευμάτων": "eddy-current NDT range",
    "πλάτος επαγόμενου E = ωA (÷50, V/m)": "amplitude of induced E = ωA (÷50, V/m)",
    "πλάτος E (V/m)": "amplitude of E (V/m)",
    "πυρήνας": "core",
    "ρεύμα (kA)": "current (kA)",
    "ρυθμός μεταβολής: η αιτία των επαγόμενων τάσεων": "rate of change: the cause of induced voltages",
    "σε κοντινό μαγνητικό πεδίο χαμηλής συχνότητας\nη ανάκλαση είναι πολύ μικρότερη": "in a low-frequency magnetic near field\nreflection is much smaller",
    "σκληρό υλικό (μόνιμος μαγνήτης)": "hard material (permanent magnet)",
    "συχνότητα f (Hz)": "frequency f (Hz)",
    "συχνότητα (Hz)": "frequency (Hz)",
    "σωληνοειδές 400 Hz: επαγόμενο E": "solenoid at 400 Hz: induced E",
    "σύστημα εργαστηρίου: σύρμα ουδέτερο, φορτίο q κινείται με v": "lab frame: wire neutral, charge q moves with v",
    "σύστημα του φορτίου q: τα + κινούνται (συστολή → πυκνότερα), τα − πιο αραιά → καθαρό +": "frame of q: the + move (contraction → denser), the − are sparser → net +",
    "τάση διάσπασης (V)": "breakdown voltage (V)",
    "τάση στην αρχή του καλωδίου (V)": "voltage at the cable input (V)",
    "τομή: εδώ το φ «πηδά» 2π": "cut: here φ jumps by 2π",
    "τυποποιημένο ρεύμα κεραυνού (component A)": "standard lightning current (component A)",
    "φθαρμένη μόνωση στα 7 m (40 Ω σε 0,3 m), τέλος σωστά τερματισμένο": "chafed insulation at 7 m (40 Ω over 0.3 m), end correctly terminated",
    "φορτισμένη σφαίρα: E ∝ r, μετά 1/r²": "charged sphere: E ∝ r, then 1/r²",
    "χαλκός 0,02 mm (μανδύας καλωδίου)": "copper 0.02 mm (cable braid)",
    "χοντρό σύρμα 50 A: B ∝ s, μετά 1/s": "thick wire, 50 A: B ∝ s, then 1/s",
    "χρόνος επιστροφής (ns)": "round-trip time (ns)",
    "χρόνος (μs)": "time (μs)",
    "540 V (±270 V DC)": "540 V (±270 V DC)",
    # fragments of formatted labels
    "διάκενο 1 mm σε ": "1 mm gap at ",
    "ελάχιστο ≈ ": "minimum ≈ ",
    "κορυφή ": "peak ",
    " στα ": " at ",
    # --- laplace.py ---
    "πυκνωτής με οπλισμούς ±50 V: ισοδυναμικές (μαύρες) και δυναμικές γραμμές (χάλκινες)":
        "capacitor with plates at ±50 V: equipotentials (black) and field lines (copper)",
    "επαλήθευση: ημικύλινδρος σε ομογενές πεδίο": "check: half-cylinder in a uniform field",
    "ακριβής λύση: 1 + R²/(R + s)²": "exact solution: 1 + R²/(R + s)²",
    "αριθμητική λύση (SOR, h = 0,25 mm)": "numerical solution (SOR, h = 0.25 mm)",
    "απόσταση s πάνω από την κορυφή (mm)": "distance s above the top (mm)",
    "ημικύλινδρος r = 5 mm": "half-cylinder r = 5 mm",
    "λεπίδα 20 mm (σαν static wick)": "20 mm blade (like a static wick)",
    " πάνω από την κορυφή": " above the top",
    "σύγκλιση σε πλέγμα 101 × 101": "convergence on a 101 × 101 grid",
    "επανάληψη (sweep)": "sweep",
    "μέγιστη αλλαγή (V)": "largest change (V)",
    "SOR (ω βέλτιστο)": "SOR (optimal ω)",
    " επαναλήψεις": " sweeps",
}

_KEYS = sorted(EN, key=len, reverse=True)
_GREEK = re.compile(r"[Ͱ-Ͽἀ-῿]")
_LATIN_NAMES = set("αβγδεζηθικλμνξοπρστυφχψωΦΩΔΣΠΘΛΞΨΓ")   # single Greek letters used as symbols are fine


def to_english(s):
    for k in _KEYS:
        if k in s:
            s = s.replace(k, EN[k])
    return s


def translate_figure(fig):
    """Replace the Greek labels of a matplotlib figure in place. Returns the texts left untranslated."""
    left = []
    for t in fig.findobj(matplotlib.text.Text):
        old = t.get_text()
        if not old or not _GREEK.search(old):
            continue
        new = to_english(old)
        t.set_text(new)
        words = re.findall(r"[Ͱ-Ͽἀ-῿]{2,}", new)
        if words:
            left.append(new)
    return left
