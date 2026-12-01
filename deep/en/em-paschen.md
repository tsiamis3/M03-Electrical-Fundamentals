# Arcs at altitude: Paschen's law

An extra on electromagnetism beyond the classic examples. In L02 we saw that air "breaks down" at about 3 MV/m. That holds only at ground-level pressure. At 12 km the pressure is one fifth, and the voltage needed for a spark does **not** simply drop in proportion: it does something more interesting. For modern "more-electric" aircraft, with ±270 V DC and electric machines of hundreds of volts, this is a design issue. You do not need it for the exam.

Sources: **Raizer**, *Gas Discharge Physics*, ch. 7; **Lieberman & Lichtenberg**, *Principles of Plasma Discharges*, ch. 14.

---

## 1. The Townsend avalanche

**Theory (Raizer ch. 7).** Air always contains a few free electrons, from cosmic rays and radioactivity. In a field $E$ they are accelerated between two collisions with molecules. If they gain enough energy, they ionize the molecule and free a new electron: an **avalanche**. The number of ionizations per metre is:

$$\alpha = A\,p\,\exp\!\left(-\frac{B\,p}{E}\right)$$

The positive ions that hit the cathode knock out new electrons with probability $\gamma$. The discharge becomes **self-sustaining**, and we have a spark, when $\gamma\,(e^{\alpha d} - 1) = 1$. Solving for the voltage $V = Ed$:

$$V_b = \frac{B\,(pd)}{\ln(A\,pd) - \ln\!\left[\ln(1 + 1/\gamma)\right]}$$

The breakdown voltage depends only on the **product** $pd$: pressure times distance. For air, $A \approx 15$ /(cm·Torr), $B \approx 365$ V/(cm·Torr), $\gamma \approx 0.01$.

**Why there is a minimum.** At large $pd$ the electrons make many collisions and never gain enough energy between them, so a strong field is needed. At very small $pd$ there are so few molecules that the avalanche has no chance to start. In between lies the **Paschen minimum**, about 300–330 V for air.

<div class="sim" data-sim="paschen"></div>

<figure><img src="assets/img/em/en/paschen.svg" alt="Paschen curve for air"><figcaption>The Paschen curve for air. The squares are a 1 mm gap at 0, 10 and 20 km (ISA pressure). The dashed line is the 540 V of a ±270 V DC bus.</figcaption></figure>

---

## 2. The minimum, and why 28 V is safe

**Exercise.** (a) Find the minimum of the curve. (b) Can a 28 V DC bus cause a spark in air, at any altitude and any gap?

**Solution.** (a) Differentiating with respect to $pd$, the minimum is at

$$(pd)_{\min} = \frac{e\,\ln(1 + 1/\gamma)}{A} = \frac{2.718\times4.615}{15} \approx 0.84\ \text{Torr·cm}$$

$$V_{\min} = \frac{e\,B\,\ln(1 + 1/\gamma)}{A} \approx 305\ \text{V}$$

Measurements give about 327 V.

(b) **No.** Below about 300 V no distance and no pressure gives a self-sustaining discharge in air. The arcs we see at 28 V contacts when a circuit opens are a different phenomenon: metal evaporating from the contact and the self-inductance of the circuit (3.11), not breakdown of the air.

---

## 3. Altitude and ±270 V DC

**Exercise.** A ±270 V DC bus has 540 V between its two conductors. Find for which gaps the breakdown voltage falls below 540 V: (a) at ground level, (b) in an unpressurized bay at 12 km (145 Torr), (c) at 20 km (41 Torr).

**Solution.** We solve $V_b(pd) = 540$ V numerically. This gives $pd$ from 0.40 to 3.7 Torr·cm, and we divide by the pressure:

| Altitude | Pressure | Dangerous gaps |
| --- | --- | --- |
| 0 km | 760 Torr | 0.005–0.05 mm |
| 12 km | 145 Torr | 0.03–0.25 mm |
| 20 km | 41 Torr | 0.1–0.9 mm |

At ground level the dangerous gaps are thinner than a hair: even the smallest flaws in the insulation are larger. At 20 km they are typical distances in connectors, terminals and windings. For this reason, designing high-voltage systems for high altitude includes **partial discharge** tests at low pressure. Small discharges inside voids in the insulation wear it away slowly, without being seen.

---

## 4. History

**Friedrich Paschen** published his measurements in 1889. He measured spark voltages between metal spheres in air, hydrogen and carbon dioxide, at various pressures, and found that only $pd$ matters. The avalanche theory was formulated by **John Sealy Townsend** in Oxford, around 1900–1910. The same phenomena explain neon lamps, Geiger counters, and the plasma in corridor lights and plasma displays.

---

**Further reading:**
- Raizer, *Gas Discharge Physics*, ch. 7.
- Lieberman & Lichtenberg, ch. 14.
- For aircraft: papers on "partial discharge in more-electric aircraft" in IEEE Transactions on Dielectrics and Electrical Insulation.
