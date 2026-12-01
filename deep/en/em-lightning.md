# Lightning strikes on aircraft

An extra on electromagnetism beyond the classic examples. An airliner is struck by lightning on average about once a year, and most of the time **it triggers** the lightning itself: the airframe sits in the field of the cloud and sets off the discharge. Here we see what 200 kA passing through an aircraft for a few μs does to it, using the laws of Module 3. You do not need it for the exam.

Sources: **SAE ARP5412** (waveforms), **SAE ARP5414** (zoning), **Fisher, Plumer & Perala**, *Lightning Protection of Aircraft* (2nd ed.).

---

## 1. The standard current

**Theory (ARP5412).** For certification, lightning is described by standard "components". The first and strongest, **component A**, is a double exponential:

$$i(t) = I_0\left(e^{-\alpha t} - e^{-\beta t}\right), \quad I_0 = 218\,810\ \text{A},\ \alpha = 11\,354\ \text{s}^{-1},\ \beta = 647\,265\ \text{s}^{-1}$$

It is followed by an intermediate current (B), a continuing current of hundreds of A for up to 1 s that carries about 200 C (C), and restrikes (D).

<figure><img src="assets/img/em/en/lightning.svg" alt="Lightning current waveform component A and di/dt"><figcaption>Left: the current of component A (logarithmic time scale). Right: its rate of change, which reaches 140 kA/μs and sets the induced voltages.</figcaption></figure>

**Exercise.** From the double exponential, find the peak current, the time of the peak, the maximum $di/dt$, the charge, and the **action integral** $\int i^2\,dt$.

**Solution.** The peak is where $di/dt = 0$:

$$t_p = \frac{\ln(\beta/\alpha)}{\beta - \alpha} \approx 6.4\ \mu\text{s}, \qquad i(t_p) \approx 200\ \text{kA}$$

The maximum $di/dt$ is at $t = 0$: $I_0(\beta - \alpha) \approx 1.4\times10^{11}$ A/s $= 140$ kA/μs.

$$Q = I_0\left(\frac{1}{\alpha} - \frac{1}{\beta}\right) \approx 19\ \text{C}, \qquad \int_0^\infty i^2\,dt = I_0^2\left(\frac{1}{2\alpha} + \frac{1}{2\beta} - \frac{2}{\alpha+\beta}\right) \approx 2\times10^6\ \text{A}^2\text{s}$$

The constants were chosen precisely to give these round values.

---

## 2. Heating a bonding strap

**Theory.** 6 μs is far too short for heat to escape, so all the $I^2R$ energy stays in the metal (adiabatic heating). For a conductor of cross-section $S$:

$$\Delta T = \frac{\rho_e}{S^2\,d\,c}\int i^2\,dt$$

with $\rho_e$ the resistivity, $d$ the density and $c$ the specific heat.

**Exercise.** How hot does a copper strap of 5, 10 and 25 mm² cross-section get when the whole of component A passes through it?

**Solution.** For copper, $\rho_e = 1.68\times10^{-8}$ Ω·m, $d = 8960$ kg/m³, $c = 385$ J/(kg·K):

| Cross-section | $\Delta T$ |
| --- | --- |
| 5 mm² | ≈ 390 K |
| 10 mm² | ≈ 97 K |
| 25 mm² | ≈ 16 K |

The heating goes as $1/S^2$. Half the cross-section means four times the heating. A strap that is worn or has broken strands can melt in a lightning strike. That is why minimum cross-sections and inspections of bonding straps are in the maintenance manual.

---

## 3. Magnetic forces: the pinch effect

**Exercise.** Two parallel conductors 5 cm apart each carry 200 kA in the same direction. What force per metre do they exert on each other?

**Solution.** From Ampère's law (L03, [Maxwell's equations](deep.html?id=maxwell)):

$$\frac{F}{L} = \frac{\mu_0 I^2}{2\pi d} = \frac{4\pi\times10^{-7}\times(2\times10^5)^2}{2\pi\times0.05} = 1.6\times10^5\ \text{N/m}$$

That is 160 kN per metre, like a weight of 16 tonnes per metre, for a few μs. Parallel currents attract. Thin tubes or cables carrying lightning current are **crushed** by their own magnetic field (the pinch effect), and this has been seen in tests and on aircraft.

---

## 4. Indirect effects: induced voltages

**Theory.** Even if the current touches no wiring, its magnetic field changes at a rate $dB/dt$. By Faraday's law, every wiring loop of area $A$ picks up a voltage:

$$\mathcal{E} = A\,\frac{dB}{dt} = A\,\frac{\mu_0}{2\pi r}\frac{di}{dt}$$

**Exercise.** What voltage appears in a 1 m² loop, 1 m from the lightning channel, at the moment of maximum $di/dt$, if there were no shielding at all?

**Solution.**

$$\frac{dB}{dt} = \frac{\mu_0}{2\pi r}\frac{di}{dt} = 2\times10^{-7}\times1.4\times10^{11} = 2.8\times10^4\ \text{T/s}, \qquad \mathcal{E} = 28\ \text{kV}$$

No electronic unit would survive. Three factors reduce the voltage by orders of magnitude: the metal fuselage (the field diffuses slowly through the aluminium, see [eddy currents](deep.html?id=em-skin)), routing cables close to the structure, and shields. In composite (carbon-fibre) fuselages a copper or aluminium mesh (expanded foil) is built in to restore the shielding.

---

## 5. The attachment point: how much metal melts

**Exercise.** The continuing current (component C) carries 200 C through an arc that dwells at one spot on the skin. With a voltage drop at the arc root of about 10 V, how much energy goes into the aluminium and how much metal melts? (For Al: $c = 0.9$ J/(g·K), heating from 20 to 660 °C, latent heat 397 J/g.)

**Solution.**

$$E = V\,Q = 10\times200 = 2\ \text{kJ}, \qquad \frac{2000\ \text{J}}{0.9\times640 + 397\ \text{J/g}} \approx 2\ \text{g of aluminium}$$

That is a hole several mm across in thin skin. That is why surfaces in zones where the arc dwells (zone 1B, e.g. the tail section) are thicker. In flight the arc is "dragged" aft along the fuselage (swept stroke) and leaves a row of small marks. These are what the technician looks for in the post-lightning-strike inspection.

---

## 6. History

**Benjamin Franklin** showed in 1752 with his kite that lightning is electricity. Two accidents changed certification: on 8 December 1963 a **Pan Am Boeing 707** (flight 214) crashed over Maryland when lightning ignited fuel vapour in a wing tank. The result was rules for protecting fuel tanks and flame arrestors in the vents. On 24 December 1971 **LANSA flight 508** (Lockheed Electra) broke up over Peru after a lightning strike and a wing fire. Since then lightning protection has been a full branch of certification, with the zones and waveforms we saw.

---

**Further reading:**
- Fisher, Plumer & Perala, *Lightning Protection of Aircraft*: the classic book.
- SAE ARP5412 (waveforms), ARP5414 (zoning), ARP5416 (test methods).
