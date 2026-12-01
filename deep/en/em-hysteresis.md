# Ferromagnetism and the hysteresis loop

An extra on electromagnetism beyond the classic examples. In 3.10 iron "concentrates the lines" and the hysteresis loop is a shape to memorize. Here we see where it comes from: a quantum effect, magnetic domains, and how the area of the loop becomes heat in a transformer. You do not need it for the exam.

Sources: **Kittel** ch. 11–12, **Jackson** §5.8, **Cullity & Graham**, *Introduction to Magnetic Materials* (2nd ed.).

---

## 1. Where ferromagnetism comes from

**Theory (Kittel ch. 11–12).** Every electron is a tiny magnet, because of its spin. In most materials the spins pair up opposite each other and their magnets cancel. In iron, cobalt and nickel, the **exchange interaction** makes it cheaper in energy for the spins of neighbouring atoms to be **parallel**. It is not a magnetic force, but the Pauli exclusion principle together with Coulomb repulsion (Heisenberg, 1928).

The spins line up spontaneously in **magnetic domains**, from μm to mm in size. In unmagnetized iron the domains point randomly in all directions. An external field $H$ moves the **walls** between them (domains aligned with $H$ grow) and, in a strong field, rotates the whole domain. The magnetization $M$ adds to the field:

$$\mathbf{B} = \mu_0(\mathbf{H} + \mathbf{M})$$

The walls "stick" on defects in the crystal and come free suddenly: this is the Barkhausen effect, heard as crackling in a loudspeaker. Because the walls stick, the curve goes up and comes down by a **different path**. This is **hysteresis**.

<figure><img src="assets/img/em/en/hysteresis.svg" alt="Hysteresis loops for a soft and a hard magnetic material"><figcaption>Soft material (narrow loop, small Hc) for cores, hard (wide loop, large Hc) for permanent magnets. The shading is the energy lost in each cycle. The H scale differs by a factor of 1000 between the two plots.</figcaption></figure>

---

## 2. The area of the loop is heat

**Theory.** The work the source does to change the magnetization by $dB$ is $H\,dB$ per unit volume. Over a full cycle, the energy lost is the **area of the loop**:

$$w_h = \oint H\,dB \quad [\text{J/m}^3\ \text{per cycle}], \qquad p_h = f\,w_h$$

**Exercise.** For the soft material in the figure ($B_s = 1.6$ T, $H_c = 40$ A/m), the area comes out numerically as 256 J/m³. A quick check with a rectangle $4B_sH_c$ gives the same. What are the hysteresis losses at 50 Hz and at 400 Hz, in W/kg (density 7650 kg/m³)?

**Solution.**

$$p_h(50) = \frac{50\times256}{7650} \approx 1.7\ \text{W/kg}, \qquad p_h(400) = \frac{400\times256}{7650} \approx 13\ \text{W/kg}$$

Hysteresis losses go as $f$, while eddy-current losses go as $f^2$ ([eddy currents](deep.html?id=em-skin)). At 400 Hz both grow. That is why aircraft cores run at a lower $B$ than the cores of 50 Hz mains equipment.

**Steinmetz's law.** Empirically, $p_h \approx k_h f B^{1.6}$. If we lower $B$ from 1.6 to 1.2 T, the hysteresis losses drop to $(1.2/1.6)^{1.6} \approx 63\,\%$.

---

## 3. The Curie temperature: when the magnet "forgets"

**Theory (mean-field theory, Weiss).** Thermal motion scrambles the spins. Above the **Curie temperature** $T_C$ exchange loses and the material becomes merely paramagnetic. In Weiss's model (for spin ½) the spontaneous magnetization solves the equation:

$$m = \tanh\!\left(\frac{m\,T_C}{T}\right), \qquad m = \frac{M}{M_s}$$

**Exercise.** (a) Solve numerically for $T/T_C = 0.5$, $0.9$ and $0.99$. (b) For iron $T_C = 1043$ K. What energy $kT_C$ does this correspond to?

**Solution.** (a) $m = 0.96$, $0.53$ and $0.17$ respectively. The magnetization drops sharply near $T_C$.

(b) $kT_C = 1.38\times10^{-23}\times1043 \approx 1.4\times10^{-20}$ J $\approx 0.09$ eV. The exchange energy is thousands of times larger than the magnetic energy of two neighbouring atomic magnets (about $10^{-5}$ eV). This is the proof that ferromagnetism is **not** a magnetic effect but a quantum-electrostatic one.

| Material | $T_C$ |
| --- | --- |
| Iron | 770 °C |
| Cobalt | 1115 °C |
| Nickel | 358 °C |
| NdFeB (neodymium magnets) | ≈ 310 °C |

Permanent-magnet generators (PMG) must be kept well below the $T_C$ of their magnets: irreversible demagnetization begins well below it.

---

## 4. History

The word **hysteresis** (from the Greek *ὑστερέω*, "to lag behind") was introduced by **James Alfred Ewing** around 1881–1885, while studying iron. **Pierre Curie** measured in 1895 how magnetism changes with temperature. **Pierre Weiss** proposed the "molecular field" and magnetic domains in 1907, long before anyone could see them. **Charles Steinmetz** formulated the empirical loss law in 1892. **Heisenberg** explained in 1928 that Weiss's "molecular field" is the quantum exchange interaction.

---

**Further reading:**
- Kittel ch. 11–12.
- Cullity & Graham, *Introduction to Magnetic Materials*: the reference book on materials.
- Feynman, vol. II ch. 36–37 (*Ferromagnetism*, *Magnetic Materials*).
