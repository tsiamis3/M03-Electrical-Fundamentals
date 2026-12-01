# Antennas and radar

An extra on electromagnetism beyond the classic examples. An aircraft has dozens of antennas: VHF for communication, VOR and ILS, transponder, DME, GPS, weather radar, radio altimeter. Why does each have the size and shape it has? The answer follows from [Maxwell's equations](deep.html?id=maxwell) and from a single length, the wavelength. You do not need it for the exam.

Sources: **Jackson** ch. 9, **Griffiths** ch. 11, **Balanis**, *Antenna Theory* (4th ed.).

---

## 1. Why an accelerated charge radiates

**Theory (Griffiths §11.2).** A charge at rest has only its Coulomb field. A charge that is **accelerated** sends out a "wave" moving away at speed $c$, and its power is given by the Larmor formula:

$$P = \frac{q^2 a^2}{6\pi\epsilon_0 c^3}$$

In an antenna, the electrons oscillate back and forth at frequency $f$. The radiation is maximum **perpendicular** to the antenna and zero along it: a charge you see moving straight towards you shows no transverse acceleration.

To radiate efficiently, an antenna must be comparable to $\lambda$. The **radiation resistance** of a short antenna of length $l \ll \lambda$ (with a triangular current distribution) is:

$$R_{\text{rad}} \approx 20\pi^2\left(\frac{l}{\lambda}\right)^2\ \Omega$$

A λ/2 dipole has about 73 Ω, and a λ/4 monopole over a conducting plane (the fuselage) about 36 Ω.

<div class="sim" data-sim="antenna"></div>

<figure><img src="assets/img/em/en/antenna.svg" alt="Dipole radiation patterns for three lengths"><figcaption>Polar power pattern of a dipole. Short (0.1 λ) and half-wave (0.5 λ): one lobe, zero along the antenna. Long (1.5 λ): many lobes.</figcaption></figure>

---

## 2. The lengths of the aircraft's antennas

**Exercise.** Find $\lambda$ and λ/4 for: VHF COM (125 MHz), glideslope (330 MHz), transponder (1090 MHz), GPS L1 (1575.42 MHz), weather radar (9.4 GHz).

**Solution.** $\lambda = c/f$:

| System | f | λ | λ/4 |
| --- | --- | --- | --- |
| VHF COM | 125 MHz | 2.40 m | 60 cm: the familiar "blade" |
| Glideslope | 330 MHz | 0.91 m | 23 cm |
| Transponder / DME | 1090 MHz | 27.5 cm | 6.9 cm: a small "spike" |
| GPS L1 | 1575 MHz | 19 cm | patch antenna about λ/2 in the dielectric |
| Weather radar | 9.4 GHz | 3.2 cm | flat array many λ across |

For the VHF monopole the fuselage beneath it matters too, acting as a "mirror": without a conducting plane, the λ/4 monopole does not work.

---

## 3. HF antennas: when the antenna is far too small

**Exercise.** HF for oceanic flights works at 2–30 MHz. At 3 MHz λ is 100 m. A 10 m antenna is only 0.1 λ. What is its radiation resistance? If the losses (conductors, ground) are 2 Ω, what is its efficiency?

**Solution.**

$$R_{\text{rad}} \approx 20\pi^2\times0.1^2 \approx 2\ \Omega, \qquad \eta = \frac{R_{\text{rad}}}{R_{\text{rad}} + R_{\text{loss}}} = \frac{2}{2 + 2} = 50\,\%$$

The antenna also has a large capacitive reactance. That is why every HF system has an **antenna coupler**, an L–C circuit (3.14) that tunes itself automatically to each frequency, and you hear the characteristic "tune" tone when you change channel.

---

## 4. Why 400 Hz AC does not radiate

**Exercise.** A 30 m cable carries 100 A at 400 Hz. How much power does it radiate if we treat it as an antenna?

**Solution.** At 400 Hz λ is 750 km, so $l/\lambda = 4\times10^{-5}$:

$$R_{\text{rad}} \approx 20\pi^2(4\times10^{-5})^2 \approx 3\times10^{-7}\ \Omega, \qquad P = \tfrac12 I^2 R_{\text{rad}} \approx 1.6\ \text{mW}$$

The radiation is negligible. Interference from power cables happens by **induction** into nearby loops, not by radiation ([EMI](deep.html?id=em-emc)).

---

## 5. The radar equation

**Theory.** A radar sends out power $P_t$ with an antenna of gain $G$. The target, with radar cross-section $\sigma$, re-radiates it, and what comes back is:

$$P_r = \frac{P_t\,G^2\,\lambda^2\,\sigma}{(4\pi)^3\,R^4}$$

The $R^4$ factor is there because the power spreads as $1/R^2$ **on the way out** and again as $1/R^2$ **on the way back**.

**Exercise.** Rain at 50 NM gives some return signal. How much weaker is the same cloud at 100 NM?

**Solution.** $(1/2)^4 = 1/16$, i.e. −12 dB. For the same reason, to double a radar's range you need **16 times** the power. Raindrops scatter by the Rayleigh law, $\sigma \propto D^6/\lambda^4$. That is why weather radars work in X band (3.2 cm): at that λ they see rain well, at the cost that very heavy rain absorbs the signal and "hides" whatever is behind it.

---

## 6. History

**Heinrich Hertz** built the first dipole in 1887: two metal rods with a spark gap. He showed that Maxwell's waves exist and are reflected. **Guglielmo Marconi** turned the experiment into telegraphy and crossed the Atlantic in 1901. In February 1935, in the Daventry experiment, **Robert Watson-Watt** and **Arnold Wilkins** showed that a Heyford bomber could be detected by the radio waves it reflects. Within four years Britain had the Chain Home radar chain.

---

**Further reading:**
- Griffiths ch. 11.
- Jackson ch. 9 (§9.2 the dipole, §9.4 the centre-fed antenna).
- Balanis, *Antenna Theory*: the reference book.
