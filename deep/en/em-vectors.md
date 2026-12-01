# Vector analysis and potentials

An extra for the teacher, open also to any student who wants to get a little dizzy. All of electromagnetism is written with **three operators** (gradient, divergence, curl) and **one theorem** (Stokes, in its various forms). The potentials follow from these, and the potentials are not a "mathematical trick": they have topology, gauge freedom and, as quantum mechanics shows, measurable consequences where the fields are zero. You do not need it for the exam.

Sources:
- **Griffiths**, *Introduction to Electrodynamics* (4th ed.), ch. 1, 2, 5 and 10
- **Jackson** (3rd ed.), §6.2–6.4 and ch. 11
- **Schey**, *Div, Grad, Curl, and All That* (4th ed.)
- **Feynman**, vol. II ch. 2–3, 15 and 25

---

## 1. The ∇ operator: three questions to ask a field

Forget Cartesian components for a moment. Each operator is defined as a **limit**, independent of coordinates, and answers a physical question.

| Operator | Definition as a limit | Question |
| --- | --- | --- |
| Gradient $\nabla f$ | $df = \nabla f\cdot d\mathbf{l}$ | Which way does $f$ rise most steeply, and how fast? |
| Divergence $\nabla\cdot\mathbf{F}$ | $\displaystyle\lim_{\Delta V\to0}\frac{1}{\Delta V}\oint\mathbf{F}\cdot d\mathbf{a}$ | How much does the field "gush out" of a point? |
| Curl $\nabla\times\mathbf{F}$ | $\displaystyle\hat{\mathbf{n}}\cdot(\nabla\times\mathbf{F}) = \lim_{\Delta A\to0}\frac{1}{\Delta A}\oint\mathbf{F}\cdot d\mathbf{l}$ | How fast does a small paddle wheel placed in the field spin? |

<figure><img src="assets/img/em/en/vectors.svg" alt="Gradient, divergence, curl and the field around a wire"><figcaption>(a) The E of a dipole, perpendicular to the equipotentials. (b) A source: outward flux through every closed curve. (c) Rigid rotation: the curl is the same everywhere, even far from the centre. (d) The B around a wire: it circulates, but its curl is zero everywhere except on the axis.</figcaption></figure>

(c) and (d) are the first surprise. In (c), which looks like a whirlpool, the curl is constant and non-zero **everywhere**: a small wheel anywhere spins. In (d), which also looks like a whirlpool, the curl is **zero** everywhere except on the axis: on the inner side of a small loop the field is stronger, but the arc there is shorter; the product $B\cdot s\,d\phi$ is the same on both sides and the circulation cancels. You cannot tell by eye whether a field "rotates".

---

## 2. The most important delta function in physics

**Exercise.** (a) Show that $\nabla(1/r) = -\hat{\mathbf{r}}/r^2$. (b) Compute the divergence of $\hat{\mathbf{r}}/r^2$ for $r \neq 0$, and its flux through a sphere around the origin. What do you conclude?

**Solution.** (a) $1/r$ depends only on $r$, so its gradient is radial: $\frac{d}{dr}(1/r)\,\hat{\mathbf{r}} = -\hat{\mathbf{r}}/r^2$.

(b) In spherical coordinates, for $r \neq 0$:

$$\nabla\cdot\frac{\hat{\mathbf{r}}}{r^2} = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\cdot\frac{1}{r^2}\right) = 0$$

But the flux through a sphere of radius $R$:

$$\oint\frac{\hat{\mathbf{r}}}{r^2}\cdot d\mathbf{a} = \frac{1}{R^2}\cdot4\pi R^2 = 4\pi$$

The flux does not depend on $R$. The divergence is zero everywhere, and yet the flux is $4\pi$. The whole "source" is concentrated at one point:

$$\nabla\cdot\frac{\hat{\mathbf{r}}}{r^2} = 4\pi\,\delta^3(\mathbf{r}), \qquad \nabla^2\frac{1}{r} = -4\pi\,\delta^3(\mathbf{r})$$

The second relation is Poisson's equation for a point charge. $1/r$ is the **Green's function** of the Laplacian, and from it the potential of **any** charge distribution follows by superposition:

$$V(\mathbf{r}) = \frac{1}{4\pi\epsilon_0}\int\frac{\rho(\mathbf{r}')}{|\mathbf{r} - \mathbf{r}'|}\,d^3r'$$

---

## 3. Gauss, Stokes, and "the boundary of a boundary is zero"

**Theory.** The two great theorems of vector analysis:

$$\int_V(\nabla\cdot\mathbf{F})\,dV = \oint_{\partial V}\mathbf{F}\cdot d\mathbf{a} \quad(\text{Gauss})$$

$$\int_S(\nabla\times\mathbf{F})\cdot d\mathbf{a} = \oint_{\partial S}\mathbf{F}\cdot d\mathbf{l} \quad(\text{Stokes})$$

The proof is the same idea in both. Cut the volume into small cubes (or the surface into small squares). On each little piece the limit definition of §1 holds. When you add them up, the inner faces are counted twice with opposite signs and drop out. Only the outer boundary remains.

The same theorem, together with the fundamental theorem of calculus $\int_a^b f'\,dx = f(b) - f(a)$, is written in one line in the language of differential forms:

$$\int_M d\omega = \int_{\partial M}\omega$$

From this follow two identities that look unrelated:

$$\nabla\times(\nabla f) = 0$$

$$\nabla\cdot(\nabla\times\mathbf{A}) = 0$$

They are the **same** statement: $d(d\omega) = 0$, or geometrically, **the boundary of a boundary is empty**. The boundary of a surface is a closed curve, and a closed curve has no ends. The boundary of a volume is a closed surface, and that has no rim. These two identities are the reason the potentials **exist**.

---

## 4. Helmholtz's theorem: why four equations are enough

**Theory (Griffiths §1.6).** A vector field that vanishes fast enough at infinity is determined **completely** by its divergence and its curl:

$$\mathbf{F} = -\nabla\Phi + \nabla\times\mathbf{A}$$

$$\Phi(\mathbf{r}) = \frac{1}{4\pi}\int\frac{\nabla'\cdot\mathbf{F}}{|\mathbf{r}-\mathbf{r}'|}\,d^3r'$$

$$\mathbf{A}(\mathbf{r}) = \frac{1}{4\pi}\int\frac{\nabla'\times\mathbf{F}}{|\mathbf{r}-\mathbf{r}'|}\,d^3r'$$

Every field is the sum of a "curl-free" piece (a gradient) and a "source-free" piece (a curl). Maxwell's equations give **exactly** the divergence and the curl of $\mathbf{E}$ and $\mathbf{B}$. That is why there are four and why they are enough. It is not a coincidence; it is the minimum required.

---

## 5. The scalar potential, and when it does **not** exist

**Theory.** In electrostatics $\nabla\times\mathbf{E} = 0$. By Stokes, $\oint\mathbf{E}\cdot d\mathbf{l}$ is zero around **every** closed curve, so the integral from $a$ to $b$ does not depend on the path. We can then define:

$$V(\mathbf{r}) = -\int_{\mathcal{O}}^{\mathbf{r}}\mathbf{E}\cdot d\mathbf{l}, \qquad \mathbf{E} = -\nabla V$$

The argument, however, has a subtle condition: every closed curve must be the boundary of a surface **inside** the region where $\nabla\times\mathbf{E} = 0$. The region must be **simply connected**.

**Exercise.** Outside a wire carrying current $I$, the magnetic field is $\mathbf{B} = \frac{\mu_0 I}{2\pi s}\hat{\boldsymbol{\phi}}$. (a) Show that $\nabla\times\mathbf{B} = 0$ for $s > 0$. (b) Find a scalar "magnetic potential" $\psi$ with $\mathbf{B} = -\nabla\psi$. (c) Why is it not a proper function?

**Solution.** (a) In cylindrical coordinates:

$$(\nabla\times\mathbf{B})_z = \frac{1}{s}\frac{\partial}{\partial s}(s B_\phi) = \frac{1}{s}\frac{\partial}{\partial s}\left(\frac{\mu_0 I}{2\pi}\right) = 0$$

(b) Since $\nabla\phi = \hat{\boldsymbol{\phi}}/s$, $\psi = -\frac{\mu_0 I}{2\pi}\phi$ works.

(c) $\phi$ is the **angle**. After a full turn around the wire it does not return to the same value but increases by $2\pi$. $\psi$ is **multivalued**: to make it a proper function, we must "cut" space with a half-plane, like the red line in figure (d). The space around a wire is **not** simply connected, because a curve around the wire cannot be shrunk to a point without crossing it. The number of turns is topological:

$$\oint\mathbf{B}\cdot d\mathbf{l} = \mu_0 I\times(\text{how many times the curve winds around the wire})$$

Ampère's law is, in essence, a **theorem of topology**. Engineers do use a scalar magnetic potential in finite-element programs for electric machines, inserting exactly such "cuts".

---

## 6. The vector potential

**Theory (Griffiths §5.4).** Since $\nabla\cdot\mathbf{B} = 0$ everywhere (there are no monopoles, [Maxwell](deep.html?id=maxwell) §2), $\mathbf{B}$ is the curl of some field:

$$\mathbf{B} = \nabla\times\mathbf{A}, \qquad \oint_C\mathbf{A}\cdot d\mathbf{l} = \int_S\mathbf{B}\cdot d\mathbf{a} = \Phi_B$$

The circulation of $\mathbf{A}$ around a curve is the **magnetic flux** through it.

**Exercise.** Find $\mathbf{A}$ for: (a) a uniform field $\mathbf{B}$, (b) an ideal long solenoid of radius $R$ with field $B_0$ inside and zero outside.

**Solution.** (a) $\mathbf{A} = \tfrac12\mathbf{B}\times\mathbf{r}$ gives $\nabla\times\mathbf{A} = \mathbf{B}$, as is easy to check for $\mathbf{B} = B\hat{\mathbf{z}}$: $\mathbf{A} = \tfrac{B}{2}(-y, x, 0)$. It is exactly the "rigid rotation" of figure (c).

(b) By symmetry $\mathbf{A} = A_\phi(s)\hat{\boldsymbol{\phi}}$. The circulation around a circle of radius $s$ equals the flux it encloses:

$$2\pi s A_\phi = \begin{cases}\pi s^2 B_0 & s < R\\ \pi R^2 B_0 & s > R\end{cases} \quad\Rightarrow\quad A_\phi = \begin{cases}B_0 s/2 & s < R\\ B_0R^2/(2s) & s > R\end{cases}$$

**Outside the solenoid $\mathbf{B}$ is zero, but $\mathbf{A}$ is not.** It falls as $1/s$, and its circulation around the solenoid is always $\Phi$.

<figure><img src="assets/img/em/en/solenoid.svg" alt="B, A and induced E around a solenoid"><figcaption>An ideal solenoid at 400 Hz. B exists only inside; A and the induced electric field spread outside too, where B = 0.</figcaption></figure>

---

## 7. Time-varying fields: the transformer that does not "see" B

**Theory.** Faraday's law, $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t = -\partial(\nabla\times\mathbf{A})/\partial t$, can be written:

$$\nabla\times\left(\mathbf{E} + \frac{\partial\mathbf{A}}{\partial t}\right) = 0 \quad\Rightarrow\quad \mathbf{E} = -\nabla V - \frac{\partial\mathbf{A}}{\partial t}$$

$\mathbf{E}$ is no longer a gradient. It has one piece from the charges ($-\nabla V$) and one from the change in $\mathbf{A}$.

**Exercise.** The core of a 400 Hz transformer has a radius of 2 cm and a field of amplitude 1.5 T, ideally confined inside it. A secondary turn is a circle of radius 5 cm around the core. What is the electric field on the secondary wire, and what is the EMF of one turn?

**Solution.** With no charges, $\mathbf{E} = -\partial\mathbf{A}/\partial t$. With $A_\phi = B_0R^2/(2s)\cos\omega t$ at $s = 5$ cm:

$$E_0 = \omega\frac{B_0R^2}{2s} = 2513\times\frac{1.5\times0.02^2}{2\times0.05} \approx 15\ \text{V/m}, \qquad \mathcal{E}_0 = 2\pi s E_0 = \pi R^2 B_0\,\omega \approx 4.7\ \text{V}$$

The EMF is **independent** of the shape and size of the turn, as long as it encloses the core. The secondary wire sits where $\mathbf{B} = 0$, and yet its electrons move. They are pushed by $-\partial\mathbf{A}/\partial t$, a field that spreads outside the core (3.15).

**The voltmeter paradox.** Since $\oint\mathbf{E}\cdot d\mathbf{l} \neq 0$, the "voltage between two points" **depends on the path**. Two voltmeters connected to the same two points of a circuit that encloses a changing flux, with their leads one on each side of the core, read **different** values, and both are right. Kirchhoff's voltage law (3.06) holds only if no loop encloses a changing flux. The issue was analysed by R. H. Romer in 1982 (*American Journal of Physics*), and Walter Lewin made it a famous demonstration in his MIT lectures.

---

## 8. Gauge freedom

**Theory (Jackson §6.3).** The fields do not change if we change the potentials with any function $\chi(\mathbf{r}, t)$:

$$\mathbf{A} \to \mathbf{A} + \nabla\chi, \qquad V \to V - \frac{\partial\chi}{\partial t}$$

The reason, again, is that $\nabla\times\nabla\chi = 0$. This freedom is used to simplify the equations:

- **Coulomb gauge**, $\nabla\cdot\mathbf{A} = 0$: $V$ satisfies Poisson's equation **instantaneously**, and changes everywhere the moment a charge moves. It looks like a violation of relativity, but it is not: $V$ is not measured, and $\mathbf{E}$, which is measured, propagates at $c$, because the delay "hides" in $\mathbf{A}$.
- **Lorenz gauge**, $\nabla\cdot\mathbf{A} + \frac{1}{c^2}\frac{\partial V}{\partial t} = 0$: the equations become two symmetric wave equations:

$$\nabla^2 V - \frac{1}{c^2}\frac{\partial^2 V}{\partial t^2} = -\frac{\rho}{\epsilon_0}$$

$$\nabla^2\mathbf{A} - \frac{1}{c^2}\frac{\partial^2\mathbf{A}}{\partial t^2} = -\mu_0\mathbf{J}$$

whose solutions are the **retarded potentials**:

$$V(\mathbf{r}, t) = \frac{1}{4\pi\epsilon_0}\int\frac{\rho(\mathbf{r}', t_r)}{|\mathbf{r} - \mathbf{r}'|}\,d^3r', \qquad t_r = t - \frac{|\mathbf{r} - \mathbf{r}'|}{c}$$

It is the Coulomb potential of §2, but with the charge as it **was** at the moment the signal "set off".

**Exercise.** When can we forget the delay? Compare the time light takes to cover 60 m (the length of a large aircraft) with the period at 400 Hz and at 125 MHz (VHF).

**Solution.** $60/(3\times10^8) = 0.2\ \mu$s.
- At 400 Hz the period is 2.5 ms, so the delay is $8\times10^{-5}$ of a period. Negligible: the whole AC network behaves as "instantaneous", and lumped-element circuit theory holds (3.13–3.14).
- At 125 MHz the period is 8 ns, and the delay corresponds to **25 periods**. Here cables become [transmission lines](deep.html?id=em-tdr) and conductors become [antennas](deep.html?id=em-antennas).

---

## 9. Two of Maxwell's equations "for free"

**Theory (Jackson ch. 11, Feynman II ch. 25).** In relativity $V$ and $\mathbf{A}$ combine into a four-vector $A^\mu = (V/c, \mathbf{A})$, and the fields into an antisymmetric tensor:

$$F_{\mu\nu} = \partial_\mu A_\nu - \partial_\nu A_\mu$$

In differential forms: $F = dA$. Then, from the identity $d^2 = 0$ of §3:

$$dF = d(dA) = 0$$

This one line contains **both** $\nabla\cdot\mathbf{B} = 0$ **and** Faraday's law. The two "homogeneous" Maxwell equations are not laws of nature to be confirmed: they are **identities**, which hold automatically once we write the fields in terms of potentials. The other two, Gauss and Ampère–Maxwell, become one:

$$\partial_\mu F^{\mu\nu} = \mu_0 J^\nu$$

All of electromagnetism fits in two lines.

---

## 10. Are the potentials "real"? The Aharonov–Bohm effect

**Theory (Feynman II §15-5).** In classical physics only $\mathbf{E}$ and $\mathbf{B}$ exert forces, and the potentials are aids. In quantum mechanics, however, a charged particle moving along a path picks up a phase:

$$\Delta\varphi = \frac{q}{\hbar}\int\mathbf{A}\cdot d\mathbf{l}$$

Send an electron beam past both sides of a solenoid that has a magnetic field only inside it, so that the electrons pass **only** through regions where $\mathbf{B} = 0$. The phase difference between the two paths is:

$$\Delta\varphi = \frac{e}{\hbar}\oint\mathbf{A}\cdot d\mathbf{l} = \frac{e\,\Phi}{\hbar}$$

The interference fringes **shift** when the flux inside the solenoid changes, even though the electrons never touch a magnetic field.

**Exercise.** (a) What flux shifts the fringes by one whole fringe ($\Delta\varphi = 2\pi$)? (b) What field does that require in a microscopic solenoid 1 μm in diameter?

**Solution.** (a)

$$\Phi_0 = \frac{2\pi\hbar}{e} = \frac{h}{e} \approx 4.14\times10^{-15}\ \text{Wb}$$

(b)

$$B = \frac{\Phi_0}{\pi(0.5\times10^{-6})^2} \approx \frac{4.14\times10^{-15}}{7.85\times10^{-13}} \approx 5.3\ \text{mT}$$

That is the field of a small fridge magnet, inside a wire thinner than a hair. In superconductors, where pairs of electrons with charge $2e$ move, the flux is quantized in units of $h/2e$. SQUIDs, the most sensitive magnetometers in existence, are built on this.

The effect shows that, in quantum mechanics, a local description needs $\mathbf{A}$, or equivalently $\oint\mathbf{A}\cdot d\mathbf{l}$ around loops. The topology of §5 returns: the effect exists **because** the space around the solenoid is not simply connected.

---

## 11. History: the quaternion war

**William Rowan Hamilton** discovered **quaternions** on 16 October 1843, while walking in Dublin, and carved their formula into Brougham Bridge. Maxwell partly used their notation in his *Treatise* (1873). **J. Willard Gibbs** at Yale and **Oliver Heaviside** in England, independently of each other, kept only the dot and cross products from quaternions and built the **vector analysis** we use today. Gibbs printed his notes privately in 1881–1884.

Hamilton's followers, led by **Peter Guthrie Tait**, considered this a desecration. Tait called Gibbs's system *"a sort of hermaphrodite monster"*. A polemic followed in scientific journals in the 1890s, which vectors won simply because they were more practical. Quaternions returned triumphantly a century later, in another role: they describe rotations in aircraft and spacecraft navigation systems, in computer graphics and in games, without the gimbal-lock problem.

As for the potentials: **Faraday** spoke of an "electrotonic state" of space, and Maxwell identified it with $\mathbf{A}$, which he considered fundamental. Heaviside and Hertz rejected it as superfluous and rewrote the equations with $\mathbf{E}$ and $\mathbf{B}$ alone. The gauge condition was formulated by the Dane **Ludvig Lorenz** in 1867, a different person from the Dutchman Hendrik Lorentz of the transformations, and the names are confused to this day. The solenoid effect was first predicted by **Ehrenberg and Siday** (1949), and again, more famously, by **Aharonov and Bohm** (1959). In 1986 **Akira Tonomura's** group at Hitachi confirmed it conclusively, with electrons passing around a microscopic magnetic ring covered with a superconductor, so that it was certain no magnetic field leaked out.

---

**Further reading:**
- Schey, *Div, Grad, Curl, and All That*: the most enjoyable introduction to the operators.
- Griffiths ch. 1 (vector analysis, delta, Helmholtz), §5.4 (vector potential), ch. 10 (potentials, gauges, retarded potentials).
- Jackson §6.2–6.4 and ch. 11–12.
- Feynman vol. II: ch. 2–3 (vector calculus), §15-5 (the vector potential and quantum mechanics), ch. 25 (relativistic notation), free at feynmanlectures.caltech.edu.
- R. H. Romer, *What do "voltmeters" measure?*, American Journal of Physics **50**, 1089 (1982).
- For differential forms: T. Frankel, *The Geometry of Physics*.
