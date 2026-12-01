# Transmission lines and fault finding with TDR

An extra on electromagnetism beyond the classic examples. In DC circuits (3.06) a cable is just a line with negligible resistance. But when the signal changes faster than the time it takes to cross the cable, the cable becomes a **transmission line**: a road for waves, with reflections at every discontinuity. Technicians use these reflections to find **exactly where** a cable has been cut or chafed inside the fuselage, without opening the panels. You do not need it for the exam.

Sources: **Pozar**, *Microwave Engineering* (4th ed.), ch. 2; **Jackson** ch. 8; **Griffiths** §9.

---

## 1. The telegrapher's equations

**Theory (Pozar ch. 2).** A cable has inductance $L'$ and capacitance $C'$ per metre. If we split it into small pieces and write Kirchhoff's laws (3.06) for each, we get:

$$\frac{\partial V}{\partial z} = -L'\frac{\partial I}{\partial t}, \qquad \frac{\partial I}{\partial z} = -C'\frac{\partial V}{\partial t}$$

A wave equation follows from these. Voltage and current travel with speed $v$, and their ratio is the **characteristic impedance** $Z_0$:

$$v = \frac{1}{\sqrt{L'C'}} = \frac{c}{\sqrt{\epsilon_r}}, \qquad Z_0 = \sqrt{\frac{L'}{C'}}$$

When the wave meets a load $Z_L$ different from $Z_0$, part of it is **reflected**, with coefficient:

$$\Gamma = \frac{Z_L - Z_0}{Z_L + Z_0}$$

| Load | Γ | Reflection |
| --- | --- | --- |
| Open circuit ($Z_L \to \infty$) | +1 | same sign, all the voltage |
| Short circuit ($Z_L = 0$) | −1 | opposite sign |
| Matched termination ($Z_L = Z_0$) | 0 | no reflection |

---

## 2. A coaxial cable

**Exercise.** An RG-58 coax has $L' = 250$ nH/m and $C' = 100$ pF/m. Find $Z_0$ and $v$.

**Solution.**

$$Z_0 = \sqrt{\frac{250\times10^{-9}}{100\times10^{-12}}} = 50\ \Omega, \qquad v = \frac{1}{\sqrt{250\times10^{-9}\times100\times10^{-12}}} = 2\times10^8\ \text{m/s}$$

The signal moves at 2/3 of the speed of light: this is the cable's **velocity factor**. The 50 Ω is **not** a resistance an ohmmeter measures: it is the ratio of voltage to current in the travelling wave.

---

## 3. TDR: radar for cables

**Theory.** A **time-domain reflectometer** (TDR) sends a fast voltage step and records what comes back. A reflection that arrives after time $t$ comes from a distance:

$$d = \frac{v\,t}{2}$$

The 2 is there because the signal goes out and back. The **sign** of the reflection shows what kind of fault it is, and its **height** how big.

<figure><img src="assets/img/em/en/tdr.svg" alt="Simulated TDR traces for an open, a short and chafed insulation"><figcaption>A 1 V step from a 50 Ω source (level 0.5 V). Open circuit: the voltage doubles. Short circuit: it drops to zero. Chafed insulation: a small "dip".</figcaption></figure>

**Exercise.** (a) A cable with velocity factor 0.7 gives a reflection at 140 ns. How far away is the fault? (b) At one spot the insulation has chafed and the local impedance has dropped from 50 to 40 Ω. How big is the reflection?

**Solution.** (a)

$$d = \frac{0.7\times3\times10^8\times140\times10^{-9}}{2} \approx 14.7\ \text{m}$$

(b)

$$\Gamma = \frac{40 - 50}{40 + 50} = -0.11$$

The level drops from 0.50 to 0.44 V. It is a small negative "dip", as in the figure: the insulation thinned and the capacitance increased locally. The fault does not show on an ohmmeter, because the cable is still continuous and insulated, but it shows on the TDR before it becomes a short circuit.

---

## 4. Poor termination

**Exercise.** A twisted data pair has $Z_0 \approx 100$ Ω and is connected straight to a 50 Ω input. What fraction of the voltage is reflected?

**Solution.**

$$\Gamma = \frac{50 - 100}{50 + 100} = -0.33$$

A third of the voltage comes back. On a data bus (e.g. ARINC 429 or CAN) reflections distort the pulses. That is why buses have a specified termination resistance at their ends.

---

## 5. History

The first transatlantic telegraph cable (1858) worked for only a few weeks. The company's electrician applied hundreds of volts to "push" the signal through, and the insulation burned. **William Thomson (Kelvin)** had shown that the problem was the cable's capacitance, which "smeared" the pulses. **Oliver Heaviside** wrote the telegrapher's equations (1876–1887) and showed that, if inductance is added along the line, the signal travels without distortion. The "loaded" telephone cables were built on this.

In aviation, after the **TWA 800** (1996) and **Swissair 111** (1998) accidents, in which wiring played a role, the authorities introduced the **EWIS** (Electrical Wiring Interconnection System) rules. Wiring thus became a system with its own inspection programme. TDR is one of the main tools of these inspections.

---

**Further reading:**
- Pozar, *Microwave Engineering*, ch. 2: the clearest presentation.
- Jackson ch. 8 (waveguides and transmission lines).
- FAA AC 25.1701-1 and AC 120-102 on EWIS.
