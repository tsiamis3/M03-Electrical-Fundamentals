# Where energy flows: the Poynting vector

An extra on electromagnetism beyond the classic examples. In the lesson's circuit the battery "sends" energy to the lamp through the wires. This picture gives correct results, but it is wrong about **where** the energy travels. The energy flows in the **field around** the wires, and the wires merely guide it. You do not need it for the exam.

Sources: **Jackson** §6.7, **Griffiths** §8.1, **Feynman** vol. II ch. 27.

---

## 1. Field energy and Poynting's theorem

**Theory (Griffiths §8.1).** The electromagnetic field has energy per unit volume:

$$u = \frac{\epsilon_0 E^2}{2} + \frac{B^2}{2\mu_0}$$

From Maxwell's equations a conservation law follows:

$$-\frac{\partial u}{\partial t} = \nabla\cdot\mathbf{S} + \mathbf{J}\cdot\mathbf{E}, \qquad \mathbf{S} = \frac{1}{\mu_0}\,\mathbf{E}\times\mathbf{B}$$

The energy the field loses in a volume either **leaves** through the boundary of the volume (flux of the **Poynting vector** $\mathbf{S}$, in W/m²) or is given to the charges ($\mathbf{J}\cdot\mathbf{E}$, the Joule heating $I^2R$ per unit volume). $\mathbf{S}$ shows **where** and **how fast** energy flows.

---

## 2. A resistive wire: the energy comes in from outside

In a wire carrying current, $\mathbf{E}$ points along the wire, while $\mathbf{B}$ circles around it. The product $\mathbf{E}\times\mathbf{B}$ points **radially inwards**: energy enters the wire from the space around it and becomes heat.

**Exercise.** A heating wire of length $L = 1$ m and radius $a = 0.5$ mm has 24 V across it and carries 5 A. Find $S$ at its surface and the total power going in.

**Solution.** At the surface:

$$E = \frac{V}{L} = 24\ \text{V/m}, \qquad B = \frac{\mu_0 I}{2\pi a}$$

$$S = \frac{EB}{\mu_0} = \frac{V}{L}\cdot\frac{I}{2\pi a} = \frac{24\times5}{2\pi\times0.0005\times1} \approx 3.8\times10^4\ \text{W/m}^2$$

Multiplying by the side area $2\pi a L$:

$$P = S\cdot2\pi a L = VI = 120\ \text{W} = I^2 R$$

The result is exactly the Joule power (3.08), but now we know which way it "goes".

<figure><img src="assets/img/em/en/poynting.svg" alt="Poynting vector in a coaxial cable and in a resistive wire"><figcaption>(a) In the coax, power flows in the insulation between the conductors, densest near the inner one. (b) In a resistive wire, S enters radially from outside.</figcaption></figure>

---

## 3. Coaxial cable: power travels in the insulation

**Exercise.** A coax with an inner conductor of radius $a = 1$ mm and an outer one of $b = 3.5$ mm carries 10 A at 28 V. Find $S(r)$ between the conductors and show that its integral gives the power.

**Solution.** Between the conductors:

$$E = \frac{V}{r\ln(b/a)}, \qquad B = \frac{\mu_0 I}{2\pi r} \quad\Rightarrow\quad S(r) = \frac{VI}{2\pi r^2\ln(b/a)}$$

At $r = a$, $S$ is $3.6\times10^7$ W/m², and at $r = b$ it falls to $2.9\times10^6$ W/m². We integrate over the whole annulus:

$$P = \int_a^b S(r)\,2\pi r\,dr = \frac{VI}{\ln(b/a)}\int_a^b\frac{dr}{r} = VI = 280\ \text{W}$$

**All** the power travels inside the insulation, none of it inside the copper. The copper "guides" the field and loses only its $I^2R$. That is why the quality of the dielectric matters so much in high-frequency cables.

---

## 4. Radiation: energy also has momentum

An electromagnetic wave carries momentum $S/c$ per unit area and time. When it is absorbed, it exerts a **radiation pressure** $P_{\text{rad}} = I/c$, and twice that when it is reflected.

**Exercise.** What is the pressure of sunlight (1000 W/m²), and what force does it exert on a 100 m² solar sail that absorbs all the light?

**Solution.**

$$P_{\text{rad}} = \frac{1000}{3\times10^8} \approx 3.3\ \mu\text{Pa}, \qquad F = 3.3\times10^{-6}\times100 \approx 0.33\ \text{mN}$$

The force is microscopic, but **continuous** and needs no fuel. The Japanese solar sail IKAROS (2010) used it to steer its orbit.

---

## 5. History

The theorem was published by **John Henry Poynting** in 1884. **Oliver Heaviside** found it independently at about the same time. Poynting noted in his paper that, in a simple circuit, the energy does not travel inside the wire but enters it **from the surrounding medium**, and that this conclusion was unexpected even to himself. Radiation pressure was predicted by Maxwell and measured by **Lebedev** (1900) and **Nichols & Hull** (1901).

---

**Further reading:**
- Griffiths ch. 8.
- Feynman, vol. II ch. 27 (*Field Energy and Field Momentum*), with the discussion of where energy flows in a charging capacitor, free at feynmanlectures.caltech.edu.
