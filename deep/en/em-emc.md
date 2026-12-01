# EMI, HIRF and shielding

An extra on electromagnetism beyond the classic examples. Inside an aircraft, 400 Hz power cables, radio transmitters, digital buses and sensitive sensors sit a few cm apart. Outside it there are airport radars and transmitters with fields of thousands of V/m. **Electromagnetic compatibility** (EMC) is the art of making all of this coexist without one disturbing the other, with three tools: twisted pairs, shields and proper grounding. You do not need it for the exam.

Sources: **Ott**, *Electromagnetic Compatibility Engineering* (2009); **Paul**, *Introduction to Electromagnetic Compatibility* (2nd ed.); **RTCA DO-160** (sections 15–22).

---

## 1. How interference arrives

**Theory (Ott ch. 2).** Interference arrives by four paths:

| Path | Mechanism | Depends on |
| --- | --- | --- |
| Conducted | shared conductor or shared ground | ground impedance |
| Capacitive | electric field between conductors | $dV/dt$, distance |
| Inductive | magnetic field through a loop (Faraday's law) | $dI/dt$, **loop area** |
| Radiated | wave | frequency, cable lengths relative to λ |

The distance $\lambda/2\pi$ separates the **near field** (where $E$ or $B$ dominates on its own) from the **far field** (a plane wave with $E/H = 377$ Ω).

**Exercise.** Where is the boundary between near and far field at 1 MHz and at 1 GHz?

**Solution.** At 1 MHz $\lambda/2\pi = 48$ m, at 1 GHz 4.8 cm. At HF and below, the **whole** aircraft is in the near field of each of its sources: interference there is inductive or capacitive and needs different fixes from interference by a radar.

---

## 2. The twisted pair: shrink the loop

**Exercise.** A power cable carrying 100 A at 400 Hz runs 5 cm from a 1 m signal pair, with 5 mm between the conductors. (a) What voltage is induced if the conductors are parallel? (b) If the pair has 50 twists per metre, how much remains?

**Solution.** The field at 5 cm is $B = \mu_0 I/(2\pi r) = 0.4$ mT, with an amplitude oscillating at $\omega = 2\pi\times400$.

(a) The loop has an area of $1\times0.005 = 5\times10^{-3}$ m²:

$$\mathcal{E} = \omega B A = 2513\times4\times10^{-4}\times5\times10^{-3} \approx 5\ \text{mV}$$

(b) In every twist the loop changes direction, and the voltages of successive half-twists cancel. About half a twist remains, of area $0.01\ \text{m}/2\times0.005\ \text{m} = 2.5\times10^{-5}$ m²:

$$\mathcal{E} \approx 2513\times4\times10^{-4}\times2.5\times10^{-5} \approx 25\ \mu\text{V}$$

That is 200 times less, without any shielding. That is why almost every signal cable in an aircraft is twisted.

---

## 3. Shielding: absorption and reflection

**Theory (Schelkunoff, Ott ch. 6).** A plane wave hitting a metal sheet loses energy in two ways. It is **reflected** at the surface, because the wave impedance (377 Ω) is very different from the metal's. And it is **absorbed** inside the metal, which is the [skin effect](deep.html?id=em-skin). In decibels:

$$SE = A + R, \qquad A = 8.686\,\frac{t}{\delta}\ \text{dB}, \qquad R \approx 168 - 10\log_{10}\!\left(\frac{\mu_r f}{\sigma_r}\right)\ \text{dB}$$

where $\sigma_r$ is the conductivity relative to copper.

<figure><img src="assets/img/em/en/shielding.svg" alt="Shielding effectiveness versus frequency"><figcaption>Theoretical plane-wave shielding for three sheets. The solid line is the total, the dashed one the absorption alone. In a low-frequency magnetic near field the reflection is much smaller.</figcaption></figure>

**Exercise.** A 0.1 mm aluminium sheet at 1 MHz. How much shielding does it give?

**Solution.** $\delta = 82\ \mu$m and $\sigma_r = 0.63$:

$$A = 8.686\times\frac{0.1}{0.082} \approx 10.6\ \text{dB}, \qquad R = 168 - 10\log_{10}\frac{10^6}{0.63} \approx 106\ \text{dB}, \qquad SE \approx 117\ \text{dB}$$

In theory the voltage is attenuated more than a million times. In practice shielding never gets there, for the reason in the next section.

---

## 4. The holes: a shield is only as good as its largest slot

**Theory.** A slot of length $L$ in a shield behaves like an antenna ([antennas](deep.html?id=em-antennas)). As it approaches λ/2, it lets almost the whole wave through. Roughly:

$$SE_{\text{slot}} \approx 20\log_{10}\frac{\lambda}{2L}\ \text{dB}$$

**Exercise.** A 10 cm slot in a cover (poor gasket contact, a missing screw). How much shielding remains at 100 MHz and at 1 GHz?

**Solution.** At 100 MHz $\lambda = 3$ m and $SE \approx 20\log_{10}(3/0.2) \approx 24$ dB. At 1 GHz $\lambda = 30$ cm and $SE \approx 3.5$ dB, i.e. **almost none**. The 117 dB of the sheet does not matter if one screw is missing. That is why avionics bay panels have conductive gaskets and closely spaced screws, and why the technician must put back **all** the screws and clean the contact surfaces.

---

## 5. HIRF: strong external fields

Near airport radars, military transmitters or broadcast stations, an aircraft can find itself in fields of hundreds to thousands of V/m (at pulse peak). Since 2007, protection against **HIRF** (High-Intensity Radiated Fields) has been an explicit certification requirement in the US (14 CFR 25.1317), and likewise in Europe (CS-25.1317). It requires critical systems to keep working correctly in such fields. Equipment is tested to **DO-160**, sections 20 (radiated susceptibility) and 21 (emissions).

---

## 6. History

The debate about mobile phones on aircraft, from the 1990s onwards, is the best-known side of EMC: fears of interference with navigation instruments led to studies by RTCA and to rules that changed gradually as tests showed when there is a real risk. The theory of shielding in terms of "absorption + reflection" was formulated by **Sergei Schelkunoff** at Bell Labs in 1938, borrowing the idea of impedance from transmission lines.

---

**Further reading:**
- Ott, *Electromagnetic Compatibility Engineering*: the most practical book.
- Paul, *Introduction to Electromagnetic Compatibility*.
- RTCA DO-160, sections 15–22.
