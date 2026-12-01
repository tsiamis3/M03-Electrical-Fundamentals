# Skin effect, eddy currents and NDT inspection

An extra on electromagnetism beyond the classic examples. In DC the current spreads evenly over the whole cross-section of a conductor. In AC it **crowds to the surface**. The same effect explains why transformer cores are laminated, why there are losses at 400 Hz, and how a technician finds a crack in the fuselage skin without unbolting it. You do not need it for the exam.

Sources: **Jackson** §5.18, **Griffiths** §9.4; for NDT inspection the *ASNT Nondestructive Testing Handbook*, vol. 5 (Electromagnetic Testing).

---

## 1. Why current goes to the surface

**Theory (Jackson §5.18).** Inside a conductor, Faraday's law and Ohm's law give a **diffusion** equation for the magnetic field: $\nabla^2\mathbf{B} = \mu\sigma\,\partial\mathbf{B}/\partial t$. A field oscillating at frequency $\omega$ does not have time to get in deep. The eddy currents it induces oppose its change (Lenz) and attenuate it exponentially:

$$J(x) = J_0\,e^{-x/\delta}, \qquad \delta = \sqrt{\frac{2\rho}{\omega\mu}} = \frac{1}{\sqrt{\pi f\mu\sigma}}$$

$\delta$ is the **skin depth**. At depth $\delta$, 37 % of the surface current density remains, and at $3\delta$ only 5 %.

<div class="sim" data-sim="skin"></div>

<figure><img src="assets/img/em/en/skin.svg" alt="Skin depth versus frequency and current profile"><figcaption>Left: δ falls as 1/√f, and in ferromagnetic steel it is much smaller because of μ. Right: current density in aluminium at three frequencies.</figcaption></figure>

---

## 2. The AC resistance of a conductor

**Exercise.** (a) Find $\delta$ for copper at 50 Hz, 400 Hz and 1 MHz. (b) How much larger is the resistance at 400 Hz than the DC resistance, for copper bars of 10 mm and 20 mm diameter?

**Solution.** (a) With $\rho = 1.68\times10^{-8}$ Ω·m and $\mu = \mu_0$:

$$\delta_{50} = 9.2\ \text{mm}, \qquad \delta_{400} = 3.3\ \text{mm}, \qquad \delta_{1\,\text{MHz}} = 0.065\ \text{mm}$$

(b) For a cylindrical conductor, the exact solution is given by Bessel functions of complex argument (Jackson §5.18):

$$\frac{Z}{R_{\text{DC}}} = \frac{ka}{2}\,\frac{J_0(ka)}{J_1(ka)}, \qquad k = \frac{1-j}{\delta}$$

Computed numerically:

| Diameter | $a/\delta$ at 400 Hz | $R_{\text{AC}}/R_{\text{DC}}$ |
| --- | --- | --- |
| 10 mm | 1.5 | 1.11 |
| 20 mm | 3.1 | 1.80 |

If we double the diameter, the copper is quadrupled but the resistance at 400 Hz drops only to 41 % of the previous value, instead of 25 %: the centre of the bar carries almost no current. That is why 400 Hz generators and aircraft power networks prefer stranded conductors and flat busbars.

---

## 3. Eddy currents in cores: why laminations

**Theory.** In a solid iron core, the alternating flux induces circulating currents (eddy currents, or **Foucault** currents) that heat it. If the core is cut into thin, insulated **laminations** of thickness $t$, the current loops shrink. As long as $t \ll \delta$, the loss per unit volume is:

$$p_e = \frac{\pi^2 B^2 f^2 t^2}{6\rho}$$

**Exercise.** A 400 Hz transformer core of silicon steel ($\rho = 4.7\times10^{-7}$ Ω·m, density 7650 kg/m³) with $B = 1.5$ T. What are the eddy-current losses with 0.35 mm laminations (typical for 50 Hz) and with 0.1 mm?

**Solution.**

$$t = 0.35\ \text{mm}: \quad p_e = \frac{\pi^2\times1.5^2\times400^2\times(3.5\times10^{-4})^2}{6\times4.7\times10^{-7}} \approx 1.5\times10^5\ \text{W/m}^3 \approx 20\ \text{W/kg}$$

$$t = 0.1\ \text{mm}: \quad p_e \approx 1.6\ \text{W/kg}$$

The losses go as $f^2 t^2$. At 400 Hz, 8 times the frequency of 50 Hz, laminations about 3 times thinner are needed for the same losses. That is why aircraft transformers use laminations of 0.1–0.18 mm or special alloys (3.15).

---

## 4. Eddy-current inspection (eddy current NDT)

**Theory.** A coil carrying AC is brought close to the metal and induces eddy currents to depth $\delta$. A crack interrupts the currents, changes the coil's impedance, and the instrument shows it as a shift on a plot. The technician **chooses the frequency** so that $\delta$ matches the depth to be inspected:

$$f = \frac{\rho}{\pi\mu\delta^2}$$

**Exercise.** The fuselage skin is 2024-T3 aluminium, with a conductivity of about 30 % IACS ($\rho \approx 5.75\times10^{-8}$ Ω·m). (a) At what frequency is $\delta = 1$ mm? (b) What is $\delta$ at 1 kHz, 100 kHz and 1 MHz? Which frequency would you choose for surface cracks around rivets, and which for cracks in the **second** sheet of a joint?

**Solution.** (a)

$$f = \frac{5.75\times10^{-8}}{\pi\times4\pi\times10^{-7}\times(10^{-3})^2} \approx 14.6\ \text{kHz}$$

(b) $\delta$ is 3.8 mm at 1 kHz, 0.38 mm at 100 kHz and 0.12 mm at 1 MHz.

- **Surface cracks** (fatigue around rivet holes): high frequency, 100 kHz–2 MHz. The current stays at the surface, so sensitivity is highest.
- **Cracks in a second sheet or subsurface corrosion**: low frequency, 1–10 kHz. The field gets through the first sheet, at the cost of lower sensitivity.

A single physical quantity, $\delta$, decides how the instrument is set up.

---

## 5. History

**Léon Foucault** observed in 1855 that a copper disc spinning between the poles of a magnet heats up and brakes: "Foucault currents". The skin effect was described by **Horace Lamb** (1883, for spheres), **Oliver Heaviside** (1885) and **Lord Kelvin** (1887). Kelvin even proposed tubular conductors for AC networks. Industrial eddy-current testing was developed mainly by **Friedrich Förster** in Germany, from the 1940s. Today it is one of the most common NDT methods in aircraft maintenance.

---

**Further reading:**
- Jackson §5.18 (magnetic diffusion, eddy currents).
- Griffiths §9.4 (waves in conductors).
- ASNT, *Nondestructive Testing Handbook*, vol. 5, and the eddy-current chapters of the manufacturer's NDT manual (e.g. Boeing NTM, Airbus NTM).
