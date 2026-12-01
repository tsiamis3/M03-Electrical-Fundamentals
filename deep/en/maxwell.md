# Maxwell's equations

An extra for anyone who wants to see **all** of the electromagnetism of Module 3 on one page. Four equations describe everything: the static charge of L02, the magnet and the coil (3.10, 3.11), the generator and the transformer (3.12–3.17), 400 Hz AC (3.13) and, quite unexpectedly, light. Each equation is presented separately: what it says, how it shows up on the aircraft, a solved exercise and a little history. You do not need it for the exam.

The solutions are our own. The references are:

- **Jackson**, *Classical Electrodynamics* (3rd ed.)
- **Griffiths**, *Introduction to Electrodynamics* (4th ed.)
- **Feynman**, *Lectures on Physics*, vol. II

| Equation | Phenomenon | In Module 3 | Section here |
| --- | --- | --- | --- |
| Gauss (electricity) | charge creates an electric field | 3.02 static, 3.09 capacitors | 1 |
| Gauss (magnetism) | there are no magnetic "charges" | 3.10 magnetism | 2 |
| Faraday | a changing magnetic field creates an EMF | 3.11 induction, 3.12–3.17 machines | 3 |
| Ampère–Maxwell | current and a changing E create a magnetic field | 3.10 electromagnets, 3.09 capacitors | 4 |
| All four together | electromagnetic waves, light | 3.13 AC | 5 |

---

## The four equations

In vacuum, in integral form (the one you can "read" in words) and in differential form (Jackson §6.1, Griffiths §7.3):

| | Integral form | Differential form |
| --- | --- | --- |
| Gauss (E) | $\oint_S \mathbf{E}\cdot d\mathbf{a} = \dfrac{Q_{\text{enc}}}{\epsilon_0}$ | $\nabla\cdot\mathbf{E} = \dfrac{\rho}{\epsilon_0}$ |
| Gauss (B) | $\oint_S \mathbf{B}\cdot d\mathbf{a} = 0$ | $\nabla\cdot\mathbf{B} = 0$ |
| Faraday | $\oint_C \mathbf{E}\cdot d\mathbf{l} = -\dfrac{d\Phi_B}{dt}$ | $\nabla\times\mathbf{E} = -\dfrac{\partial\mathbf{B}}{\partial t}$ |
| Ampère–Maxwell | $\oint_C \mathbf{B}\cdot d\mathbf{l} = \mu_0 I + \mu_0\epsilon_0\dfrac{d\Phi_E}{dt}$ | $\nabla\times\mathbf{B} = \mu_0\mathbf{J} + \mu_0\epsilon_0\dfrac{\partial\mathbf{E}}{\partial t}$ |

Together with the **Lorentz** force $\mathbf{F} = q(\mathbf{E} + \mathbf{v}\times\mathbf{B})$, which says what the fields do to charges, this is all of classical electrodynamics.

**A little history.** Maxwell himself never wrote these four equations. His 1865 paper, *A Dynamical Theory of the Electromagnetic Field*, had **twenty** equations in twenty unknowns, written in components. The compact vector form was given around 1884–85 by **Oliver Heaviside**, a self-taught telegraphist, and independently by **Heinrich Hertz**. For years they were called the "Hertz–Heaviside equations". Heaviside later also became famous for the theory of transmission lines (L03 going deeper, section 3).

---

## 1. Gauss's law: charge is a source of electric field

**What it says.** The flux of the electric field out of **any** closed surface equals the charge it encloses, divided by $\epsilon_0$. Field lines **start** on positive charges and **end** on negative ones (L02). Coulomb's law follows from this, taking a sphere around a point charge.

**On the aircraft.** Charge sits on the outer surface of the fuselage and the inside stays field-free (Faraday cage). Capacitors (3.09) store energy in the field between their plates.

**Exercise.** (a) A long cable carries a charge of $\lambda = 0.1\ \mu$C/m. What is the field at 1 cm? (b) Two parallel plates 10 cm × 10 cm, 1 mm apart, carry charges of ±10 nC. Find the field and the voltage between them.

**Solution.** (a) Take a Gaussian cylinder of radius $r$ and length $L$ around the cable. By symmetry, $E$ is radial and the same over the whole side surface:

$$E\,(2\pi r L) = \frac{\lambda L}{\epsilon_0} \quad\Rightarrow\quad E = \frac{\lambda}{2\pi\epsilon_0 r} = \frac{10^{-7}}{2\pi\times8.85\times10^{-12}\times0.01} \approx 1.8\times10^5\ \text{V/m}$$

This is below the breakdown limit of air (3 MV/m), but the $1/r$ dependence shows that near a very thin wire the field becomes enormous: that is where corona starts (L02 going deeper).

(b) For flat plates, Gauss gives $E = \sigma/\epsilon_0$, with $\sigma = Q/A$:

$$E = \frac{10\times10^{-9}}{0.01\times8.85\times10^{-12}} \approx 1.13\times10^5\ \text{V/m}, \qquad V = E\,d = 1.13\times10^5\times10^{-3} \approx 113\ \text{V}$$

The ratio $Q/V = 10\ \text{nC}/113\ \text{V} \approx 89$ pF is the **capacitance**, $C = \epsilon_0 A/d$, which we will meet in 3.09.

**History.** **Coulomb** measured the $1/r^2$ law in 1785 with a torsion balance. **Gauss** formulated the divergence theorem in 1813 and applied it to gravity and electricity. "Lines of force" were invented by **Faraday**, who knew almost no mathematics and thought in pictures. Maxwell later wrote that what he himself had done was to translate Faraday's ideas into mathematics.

---

## 2. Gauss's law for magnetism: there are no magnetic monopoles

**What it says.** The flux of $\mathbf{B}$ out of any closed surface is **zero**: as many lines go in as come out. Magnetic field lines have no beginning and no end; they **always close**. That is why, if you cut a magnet in half, you get two magnets, each with a north and a south pole, never a lone north pole (3.10).

**On the aircraft.** In transformer and generator cores the flux circulates inside the iron. The flux "lost" outside the core (leakage flux) reduces efficiency (3.15).

**Exercise.** A uniform field $B = 0.5$ T passes perpendicularly through a disc of radius 5 cm. (a) What is the flux? (b) How much flux passes through a hemisphere with the same rim? (c) What is the flux out of the closed surface disc + hemisphere?

**Solution.** (a)

$$\Phi = B\,\pi r^2 = 0.5\times\pi\times0.05^2 \approx 3.93\times10^{-3}\ \text{Wb} = 3.93\ \text{mWb}$$

(b) Every line that passes through the disc also passes through the hemisphere: again **3.93 mWb**, however "puffed up" the shape.

(c) On the closed surface, the flux enters through the disc (−3.93 mWb) and leaves through the hemisphere (+3.93 mWb): total **zero**. Only the rim matters. That is why in Faraday's law we speak of the flux "through a circuit", without saying which surface.

**History.** **Dirac** showed in 1931 that if even one magnetic monopole existed anywhere in the universe, electric charge would have to be quantized, as indeed it is. Ever since, monopoles have been searched for: in cosmic rays, in rocks from the Moon, and at **CERN's LHC** with the **MoEDAL** experiment. To this day none has been found, and the equation stands.

---

## 3. Faraday's law: changing magnetic flux creates an EMF

**What it says.** When the magnetic flux through a circuit changes, an electric field appears that **circulates**, and therefore an EMF:

$$\mathcal{E} = -N\frac{d\Phi_B}{dt}$$

The minus sign is **Lenz's rule**: the induced current opposes the change that caused it. Here the electric field is **no longer** conservative. Around a closed path the work is not zero, and that is exactly the EMF (L03 going deeper, section 1).

**On the aircraft.** Every generator (3.12, 3.17), every transformer (3.15), the self-inductance of coils (3.11), the ignition leads of piston engines. And one problem: sparks when a circuit with a coil is opened.

**Exercise 1.** A coil of 100 turns and area 0.01 m² sits in a field that rises uniformly from 0 to 0.5 T in 0.1 s. What is the EMF?

**Solution.**

$$\mathcal{E} = N\frac{\Delta(BA)}{\Delta t} = 100\times\frac{0.5\times0.01}{0.1} = 5\ \text{V}$$

**Exercise 2.** In an AC generator a coil of $N$ turns and area $A = 0.01$ m² rotates in a field $B = 0.5$ T with angular velocity $\omega$. How many turns are needed for the aircraft's 115 V rms at 400 Hz?

**Solution.** The flux is $\Phi = BA\cos\omega t$, so:

$$\mathcal{E}(t) = N B A\,\omega\,\sin\omega t, \qquad \mathcal{E}_{\text{peak}} = NBA\omega$$

With $\omega = 2\pi\times400 = 2513$ rad/s and $\mathcal{E}_{\text{peak}} = 115\sqrt{2} = 162.6$ V:

$$N = \frac{162.6}{0.5\times0.01\times2513} \approx 12.9 \;\Rightarrow\; 13\ \text{turns}$$

With 13 turns the peak is 163 V and the rms value 115.5 V. The sinusoidal AC voltage (3.13) comes **straight** out of Faraday's law. 400 Hz was chosen because a larger $\omega$ means the same voltage with smaller $N$ and $A$, hence lighter generators and transformers.

**History.** On 29 August 1831 **Faraday** wound two coils on the same iron ring. He saw that the galvanometer needle on the second coil moved **only at the instant** he closed or opened the circuit of the first, never while the current was steady. It was the first transformer. **Joseph Henry** in the US discovered the same effect almost at the same time, which is why the unit of inductance is called the henry. **Lenz** formulated the sign rule in 1834.

---

## 4. The Ampère–Maxwell law: currents and changing electric fields create magnetism

**What it says.** The magnetic field circles around currents (Ampère's law). Maxwell added a term: a **changing electric field** also creates a magnetic field, as if it were a current. He called this term the **displacement current**:

$$I_D = \epsilon_0\frac{d\Phi_E}{dt}$$

**Why it is needed.** Think of a capacitor being charged. Take a circle around the wire. If you stretch the surface bounded by the circle so that it passes **between** the plates, no current passes through it there. Without Maxwell's term, Ampère's law would give two different $B$ for the same circle. With the term, $\epsilon_0\,d\Phi_E/dt$ between the plates is **exactly equal** to the current in the wire, and everything fits. The same correction guarantees **conservation of charge** (the continuity equation, Jackson §6.1).

**On the aircraft.** Electromagnets, relays and contactors (3.10), the field around power cables, the compass that deviates near wiring.

**Exercise 1.** A supply cable carries 100 A DC. What is the field at 5 cm, and how does it compare with the Earth's ($\approx 50\ \mu$T)?

**Solution.** Take a circle of radius $r$ around the cable. By symmetry $B$ is the same all around the circle:

$$B\,(2\pi r) = \mu_0 I \quad\Rightarrow\quad B = \frac{\mu_0 I}{2\pi r} = \frac{4\pi\times10^{-7}\times100}{2\pi\times0.05} = 4\times10^{-4}\ \text{T} = 0.4\ \text{mT}$$

That is **8 times** the Earth's field. That is why the standby magnetic compass is placed away from DC cables, and the compass swing is done with the electrical loads running.

**Exercise 2.** A capacitor with circular plates of radius $R = 5$ cm is charged with a constant current of 2 A. What is the magnetic field **between** the plates, at $r = 2.5$ cm and $r = 5$ cm from the axis?

**Solution.** Between the plates there is no current, only the displacement current, which is spread uniformly and totals $I$. A circle of radius $r < R$ "catches" the fraction $r^2/R^2$ of that current:

$$B\,(2\pi r) = \mu_0 I \frac{r^2}{R^2} \quad\Rightarrow\quad B = \frac{\mu_0 I\, r}{2\pi R^2}$$

$$B(2.5\ \text{cm}) = \frac{4\pi\times10^{-7}\times2\times0.025}{2\pi\times0.05^2} = 4\ \mu\text{T}, \qquad B(5\ \text{cm}) = 8\ \mu\text{T}$$

At the rim it is exactly what it would be around the wire at the same distance. The rate of change of the field is enormous, $dE/dt = I/(\epsilon_0\pi R^2) \approx 2.9\times10^{13}$ V/(m·s), and yet the magnetic field it produces is tiny. That is why the displacement current escaped every experiment of the time: $\epsilon_0$ is very small.

**History.** In 1820 **Ørsted**, during a lecture, saw a compass turn next to a wire carrying current: the first link between electricity and magnetism. Within a few months **Ampère** had formulated the laws of the forces between currents. **Maxwell** added the displacement current in 1861–62 (*On Physical Lines of Force*). He did it with a mechanical model of the "ether" made of vortices and gears, which today we regard as scaffolding: when the building was finished, the scaffolding was taken down and the equations remained.

---

## 5. All together: electromagnetic waves and light

**What it says.** In vacuum, far from charges and currents, Faraday says a changing $\mathbf{B}$ creates $\mathbf{E}$, and Ampère–Maxwell says a changing $\mathbf{E}$ creates $\mathbf{B}$. Each field "pushes" the other and they travel together. Combining the two equations gives the wave equation (Jackson §7.1, Griffiths §9.2):

$$\nabla^2\mathbf{E} = \mu_0\epsilon_0\frac{\partial^2\mathbf{E}}{\partial t^2}, \qquad c = \frac{1}{\sqrt{\mu_0\epsilon_0}}$$

In the wave, $\mathbf{E}$ and $\mathbf{B}$ are perpendicular to each other and to the direction of travel, with $E = cB$.

**On the aircraft.** VHF radios, transponder, weather radar, GPS: all are solutions of this equation. 400 Hz AC is also a "wave", but with a wavelength of 750 km, so inside the aircraft it behaves like an instantaneous circuit.

**Exercise.** (a) Calculate $c$ from $\mu_0 = 4\pi\times10^{-7}$ H/m and $\epsilon_0 = 8.854\times10^{-12}$ F/m. (b) Sunlight arrives with an intensity of about 1000 W/m². What are the amplitudes of its electric and magnetic fields? (For a plane wave, $I = \tfrac12 c\,\epsilon_0 E_0^2$.) (c) What is the wavelength at 400 Hz?

**Solution.** (a)

$$c = \frac{1}{\sqrt{4\pi\times10^{-7}\times8.854\times10^{-12}}} \approx 2.998\times10^8\ \text{m/s}$$

(b)

$$E_0 = \sqrt{\frac{2I}{c\,\epsilon_0}} = \sqrt{\frac{2\times1000}{2.998\times10^8\times8.854\times10^{-12}}} \approx 868\ \text{V/m}, \qquad B_0 = \frac{E_0}{c} \approx 2.9\ \mu\text{T}$$

The magnetic field of light is about 17 times smaller than the Earth's, but it reverses direction hundreds of trillions of times a second.

(c)

$$\lambda = \frac{c}{f} = \frac{3\times10^8}{400} = 750\ \text{km}$$

**History.** Maxwell calculated the speed of his waves from the ratio of electric to magnetic units, which **Weber** and **Kohlrausch** had measured in 1856 with capacitors and galvanometers, with no connection to optics. He found a value very close to the speed of light that **Fizeau** had measured in 1849 with a toothed wheel. In 1862 he wrote: *"We can scarcely avoid the inference that light consists in the transverse undulations of the same medium which is the cause of electric and magnetic phenomena."* Light was electromagnetism.

Maxwell died in 1879, before seeing it confirmed. In 1887–88 **Hertz** produced and detected such waves in the laboratory, with a spark gap and a wire loop. He showed that they are reflected, refracted and travel at speed $c$. Asked what they would be good for, he reportedly answered that they had no practical use. A few years later **Marconi** was sending signals across the Atlantic (1901). The fact that the speed $c$ comes out the same for everyone, without reference to any "ether", led **Einstein** to special relativity (1905). His paper is titled *On the Electrodynamics of Moving Bodies*.

---

**Further reading:**
- Griffiths ch. 7 and 9: the clearest introduction to the equations and to waves.
- Jackson ch. 6 and 7.
- Feynman, *Lectures on Physics*, vol. II, ch. 18 (*The Maxwell Equations*), free at feynmanlectures.caltech.edu.
- For the history: N. Forbes & B. Mahon, *Faraday, Maxwell, and the Electromagnetic Field* (2014), and B. Mahon, *The Man Who Changed Everything* (2003), a biography of Maxwell.
