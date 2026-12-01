# From vector analysis to Maxwell: six worked examples

An extra for the teacher. In the extra [Vector analysis and potentials](deep.html?id=em-vectors) we saw the tools, and in [Maxwell's equations](deep.html?id=maxwell) the laws. Here we tie them together. Each example takes **one** tool of vector analysis and shows how it becomes **one** law, in integral and in differential form, with every intermediate step. They are classic textbook problems (Griffiths ch. 2, 5, 7, 9), solved from scratch with our own numbers, and the results have also been checked symbolically.

| # | Tool | Law | Problem |
| --- | --- | --- | --- |
| 1 | divergence theorem | Gauss | charged sphere |
| 2 | Stokes' theorem | Ampère | thick wire |
| 3 | curl, line integral | $\nabla\times\mathbf{E} = 0$ | is this an electrostatic field? |
| 4 | Stokes with time | Faraday | 400 Hz solenoid |
| 5 | $\nabla\cdot(\nabla\times) = 0$ | Ampère–Maxwell | charging capacitor |
| 6 | $\nabla\times\nabla\times$ | all four | plane wave |

At the end there is a table with the divergence, curl and Laplacian in cylindrical and spherical coordinates.

---

## 1. Divergence theorem → Gauss's law: a charged sphere

**The link.** Gauss's law in integral form says that the flux out of a closed surface is the enclosed charge divided by $\epsilon_0$. The divergence theorem turns the flux into a volume integral:

$$\oint_S\mathbf{E}\cdot d\mathbf{a} = \int_V(\nabla\cdot\mathbf{E})\,dV$$

$$\frac{Q_{\text{enc}}}{\epsilon_0} = \int_V\frac{\rho}{\epsilon_0}\,dV$$

The two right-hand sides are equal for **every** volume $V$, so the integrands are equal at every point:

$$\nabla\cdot\mathbf{E} = \frac{\rho}{\epsilon_0}$$

**Problem.** A sphere of radius $R = 10$ cm carries a charge $Q = 10$ nC spread uniformly through its volume. (a) Find $\mathbf{E}$ inside and outside. (b) Verify the differential form. (c) Find the potential and check Poisson's equation.

**Solution.** (a) By symmetry, $\mathbf{E} = E(r)\hat{\mathbf{r}}$. Take a Gaussian sphere of radius $r$. The flux is $E(r)\cdot4\pi r^2$.

- For $r < R$ it encloses a charge $Q\,r^3/R^3$:

$$E\,4\pi r^2 = \frac{Q r^3}{\epsilon_0 R^3} \quad\Rightarrow\quad E = \frac{Q\,r}{4\pi\epsilon_0 R^3}$$

- For $r > R$ it encloses all of $Q$:

$$E = \frac{Q}{4\pi\epsilon_0 r^2}$$

Numerically, the density is $\rho = Q/(\tfrac43\pi R^3) = 2.39\ \mu$C/m³, and at the surface $E(R) = 8.99$ kV/m.

(b) In spherical coordinates, for a radial field:

$$\nabla\cdot\mathbf{E} = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2E_r\right)$$

- Inside:

$$\frac{1}{r^2}\frac{d}{dr}\left(\frac{Q r^3}{4\pi\epsilon_0 R^3}\right) = \frac{3Q}{4\pi\epsilon_0 R^3} = \frac{\rho}{\epsilon_0} \quad \checkmark$$

- Outside: $r^2E_r = Q/4\pi\epsilon_0$ is constant, so $\nabla\cdot\mathbf{E} = 0$ ✓. There is no charge there.

The differential form is **local**: at each point it "sees" only the charge there. The integral form is **global**: it counts all the charge inside the surface.

(c) We integrate $V(r) = -\int_\infty^r E\,dr$:

- Outside: $V = Q/(4\pi\epsilon_0 r)$.
- Inside: we add the piece from $R$ to $r$:

$$V(r) = \frac{Q}{4\pi\epsilon_0 R}\left(\frac{3}{2} - \frac{r^2}{2R^2}\right)$$

At the centre $V(0) = 1.35$ kV, at the surface $V(R) = 0.90$ kV. Check with the Laplacian:

$$\nabla^2V = \frac{1}{r^2}\frac{d}{dr}\left(r^2\frac{dV}{dr}\right) = \frac{1}{r^2}\frac{d}{dr}\left(-\frac{Q r^3}{4\pi\epsilon_0 R^3}\right) = -\frac{3Q}{4\pi\epsilon_0R^3} = -\frac{\rho}{\epsilon_0} \quad \checkmark$$

Three levels (flux, divergence, Laplacian) say the same thing.

<figure><img src="assets/img/em/en/maxwell-profiles.svg" alt="Field profiles of a sphere, a wire and a solenoid"><figcaption>The same pattern three times: proportional to distance inside, decaying outside. It is the signature of Gauss and Stokes in symmetric problems.</figcaption></figure>

---

## 2. Stokes' theorem → Ampère's law: a thick wire

**The link.** Ampère's law in integral form:

$$\oint_C\mathbf{B}\cdot d\mathbf{l} = \mu_0 I_{\text{enc}} = \mu_0\int_S\mathbf{J}\cdot d\mathbf{a}$$

Stokes turns the left-hand side into $\int_S(\nabla\times\mathbf{B})\cdot d\mathbf{a}$. The equality holds for every surface, so:

$$\nabla\times\mathbf{B} = \mu_0\mathbf{J}$$

**Problem.** A copper conductor of radius $a = 2$ mm carries 50 A, spread uniformly (DC). (a) Find $\mathbf{B}$ inside and outside. (b) Verify the differential form in cylindrical coordinates. (c) What changes if the current is not uniform but $J = \kappa s$?

**Solution.** (a) By symmetry $\mathbf{B} = B(s)\hat{\boldsymbol{\phi}}$. Take an Amperian circle of radius $s$, where $\oint\mathbf{B}\cdot d\mathbf{l} = 2\pi s B$.

- Inside it encloses a current $I s^2/a^2$:

$$B = \frac{\mu_0 I s}{2\pi a^2}$$

- Outside it encloses all of $I$:

$$B = \frac{\mu_0 I}{2\pi s}$$

The current density is $J = I/\pi a^2 \approx 4\times10^6$ A/m², and at the surface $B(a) = 5$ mT, a hundred times the Earth's field.

(b) For $\mathbf{B} = B_\phi(s)\hat{\boldsymbol{\phi}}$, the only component of the curl is:

$$(\nabla\times\mathbf{B})_z = \frac{1}{s}\frac{\partial}{\partial s}(sB_\phi)$$

- Inside:

$$\frac{1}{s}\frac{d}{ds}\left(\frac{\mu_0 I s^2}{2\pi a^2}\right) = \frac{\mu_0 I}{\pi a^2} = \mu_0 J \quad \checkmark$$

- Outside: $sB_\phi = \mu_0 I/2\pi$ is constant, so the curl is zero ✓. Here we meet again the "field that circulates without curl" of the previous extra.

(c) With $J = \kappa s$, the current inside radius $s$ is:

$$I(s) = \int_0^s\kappa s'\cdot2\pi s'\,ds' = \frac{2\pi\kappa s^3}{3} \quad\Rightarrow\quad B = \frac{\mu_0 I(s)}{2\pi s} = \frac{\mu_0\kappa s^2}{3}$$

Check: $\frac{1}{s}\frac{d}{ds}\left(\frac{\mu_0\kappa s^3}{3}\right) = \mu_0\kappa s = \mu_0 J$ ✓. Such a distribution, with more current towards the outside, is a first approximation to the [skin effect](deep.html?id=em-skin) in AC.

---

## 3. Curl and line integrals: is this an electrostatic field?

**The link.** In electrostatics $\nabla\times\mathbf{E} = 0$ (Faraday with $\partial\mathbf{B}/\partial t = 0$). A field with non-zero curl **cannot** be produced by static charges, however cleverly we arrange them.

**Problem.** Two fields are given ($k$ a constant with suitable units):

$$\mathbf{E}_1 = k\left(y^2,\ 2xy + z^2,\ 2yz\right)$$

$$\mathbf{E}_2 = k\left(xy,\ 2yz,\ 3xz\right)$$

(a) Which one can be electrostatic? (b) For that one, find the potential and the charge density that produces it. (c) For the other, compute $\oint\mathbf{E}\cdot d\mathbf{l}$ around a square and verify Stokes.

**Solution.** (a) In Cartesian coordinates:

$$\nabla\times\mathbf{E} = \left(\frac{\partial E_z}{\partial y} - \frac{\partial E_y}{\partial z},\ \frac{\partial E_x}{\partial z} - \frac{\partial E_z}{\partial x},\ \frac{\partial E_y}{\partial x} - \frac{\partial E_x}{\partial y}\right)$$

- For $\mathbf{E}_1$: $(2z - 2z,\ 0 - 0,\ 2y - 2y) = \mathbf{0}$. **It can be electrostatic.**
- For $\mathbf{E}_2$: $k(0 - 2y,\ 0 - 3z,\ 0 - x) = -k(2y, 3z, x) \neq 0$. **Impossible.**

(b) We integrate $V = -\int\mathbf{E}_1\cdot d\mathbf{l}$ from the origin to $(x, y, z)$. The result does not depend on the path, so we choose the most convenient one: first along $x$, then along $y$, then along $z$.

- From $(0,0,0)$ to $(x,0,0)$: $E_x = k\cdot0^2 = 0$, contribution 0.
- From $(x,0,0)$ to $(x,y,0)$: $E_y = k(2xy' + 0)$, so $\int_0^y 2kxy'\,dy' = kxy^2$.
- From $(x,y,0)$ to $(x,y,z)$: $E_z = 2kyz'$, so $\int_0^z 2kyz'\,dz' = kyz^2$.

$$V(x,y,z) = -k\left(xy^2 + yz^2\right)$$

Check: $-\nabla V = k\left(y^2,\ 2xy + z^2,\ 2yz\right) = \mathbf{E}_1$ ✓. From Gauss:

$$\rho = \epsilon_0\nabla\cdot\mathbf{E}_1 = \epsilon_0k(0 + 2x + 2y) = 2\epsilon_0 k(x + y)$$

A specific, non-uniform cloud of charge produces this field.

(c) A square of side 1 in the plane $z = 0$, traversed $(0,0)\to(1,0)\to(1,1)\to(0,1)\to(0,0)$. At $z = 0$, $\mathbf{E}_2 = k(xy, 0, 0)$.

| Side | Integral |
| --- | --- |
| $y = 0$, $x$: 0 → 1 | $E_x = 0$ → **0** |
| $x = 1$, $y$: 0 → 1 | $E_y = 0$ → **0** |
| $y = 1$, $x$: 1 → 0 | $\int_1^0 kx\,dx = -k/2$ |
| $x = 0$, $y$: 1 → 0 | $E_y = 0$ → **0** |

$$\oint\mathbf{E}_2\cdot d\mathbf{l} = -\frac{k}{2}$$

Stokes: $\int(\nabla\times\mathbf{E}_2)\cdot\hat{\mathbf{z}}\,da = \int_0^1\!\!\int_0^1(-kx)\,dx\,dy = -k/2$ ✓.

A charge going around the square would gain or lose energy with no source: a perpetual-motion machine. That is why $\mathbf{E}_2$ cannot be static. It **can**, however, be an induced field, if there is a changing $\mathbf{B}$ with $\partial\mathbf{B}/\partial t = k(2y, 3z, x)$. Then the energy comes from that, as in the next example.

---

## 4. Stokes with time → Faraday's law: a 400 Hz solenoid

**The link.** Faraday in integral form:

$$\oint_C\mathbf{E}\cdot d\mathbf{l} = -\frac{d}{dt}\int_S\mathbf{B}\cdot d\mathbf{a}$$

If the curve is stationary, the derivative goes inside the integral. Stokes on the left-hand side gives:

$$\int_S(\nabla\times\mathbf{E})\cdot d\mathbf{a} = -\int_S\frac{\partial\mathbf{B}}{\partial t}\cdot d\mathbf{a} \quad\Rightarrow\quad \nabla\times\mathbf{E} = -\frac{\partial\mathbf{B}}{\partial t}$$

**Problem.** A long solenoid of radius $R = 2$ cm with field $B(t) = B_0\sin\omega t$, $B_0 = 1.5$ T, $f = 400$ Hz, zero outside. (a) Find the induced $\mathbf{E}$ inside and outside. (b) Verify the differential form. (c) What is its direction?

**Solution.** (a) By symmetry $\mathbf{E} = E_\phi(s)\hat{\boldsymbol{\phi}}$: its lines are circles, like those of $\mathbf{B}$ around a wire. On a circle of radius $s$:

- Inside:

$$2\pi s E_\phi = -\pi s^2\dot B \quad\Rightarrow\quad E_\phi = -\frac{s}{2}\dot B$$

- Outside:

$$2\pi s E_\phi = -\pi R^2\dot B \quad\Rightarrow\quad E_\phi = -\frac{R^2}{2s}\dot B$$

With $\dot B = B_0\omega\cos\omega t$, the amplitude at $s = R$ is $\tfrac{R}{2}B_0\omega = 0.01\times1.5\times2513 \approx 38$ V/m.

(b) $(\nabla\times\mathbf{E})_z = \frac{1}{s}\frac{\partial}{\partial s}(sE_\phi)$.

- Inside:

$$\frac{1}{s}\frac{d}{ds}\left(-\frac{s^2}{2}\dot B\right) = -\dot B \quad \checkmark$$

- Outside: $sE_\phi$ is constant, so the curl is zero. Correct, since $\dot B = 0$ there ✓.

The mathematical structure is **exactly** the same as in example 2, with $-\partial\mathbf{B}/\partial t$ in place of $\mu_0\mathbf{J}$. Whatever you know about $\mathbf{B}$ around currents, you also know about $\mathbf{E}$ around a changing flux. The figure above shows it: the last two profiles have the same shape.

(c) The minus sign is Lenz's rule: when $B$ grows along $+z$, $\mathbf{E}$ drives a current that makes a field along $-z$, in any conductor that surrounds the core (3.11 slide 22). And outside the core, where $\mathbf{B} = 0$, $\mathbf{E}$ exists: that is how a transformer secondary works.

---

## 5. $\nabla\cdot(\nabla\times) = 0$ → the displacement current: a charging capacitor

**The link.** Take the divergence of Ampère's law without Maxwell's correction. Since $\nabla\cdot(\nabla\times\mathbf{B}) = 0$ identically:

$$0 = \nabla\cdot(\nabla\times\mathbf{B}) = \mu_0\nabla\cdot\mathbf{J}$$

This says $\nabla\cdot\mathbf{J} = 0$ **always**, which is wrong. In a charging capacitor, current flows into the plate and does not flow out. The **continuity equation**, i.e. conservation of charge, says $\nabla\cdot\mathbf{J} = -\partial\rho/\partial t$. Maxwell added the missing term. From Gauss, $\rho = \epsilon_0\nabla\cdot\mathbf{E}$, so:

$$\nabla\cdot\left(\mathbf{J} + \epsilon_0\frac{\partial\mathbf{E}}{\partial t}\right) = 0 \quad\Rightarrow\quad \nabla\times\mathbf{B} = \mu_0\mathbf{J} + \mu_0\epsilon_0\frac{\partial\mathbf{E}}{\partial t}$$

The correction was **not** guessed: it is forced by a mathematical identity and conservation of charge.

**Problem.** A capacitor with circular plates of radius $R = 5$ cm, $d = 1$ mm apart, is charged with a constant current $I = 2$ A. (a) Find $\partial E/\partial t$ between the plates. (b) Find $\mathbf{B}$ between the plates. (c) Compute the flux of the Poynting vector through the side of the capacitor and show that it equals the rate at which its energy increases.

**Solution.** (a) The field between the plates is $E = \sigma/\epsilon_0 = Q/(\epsilon_0\pi R^2)$, so:

$$\frac{\partial E}{\partial t} = \frac{I}{\epsilon_0\pi R^2} \approx 2.9\times10^{13}\ \text{V/(m·s)}$$

(b) Between the plates $\mathbf{J} = 0$. On a circle of radius $s < R$:

$$2\pi sB = \mu_0\epsilon_0\frac{\partial E}{\partial t}\pi s^2 = \mu_0 I\frac{s^2}{R^2} \quad\Rightarrow\quad B = \frac{\mu_0 I\,s}{2\pi R^2}$$

At the rim $B(R) = \mu_0 I/(2\pi R) = 8\ \mu$T, **exactly** what it would be around the supply wire at the same distance. The "displacement current" $\epsilon_0\,d\Phi_E/dt$ continues the wire's current through the gap.

(c) At the rim ($s = R$), $\mathbf{E}$ is along $\hat{\mathbf{z}}$ and $\mathbf{B}$ along $\hat{\boldsymbol{\phi}}$. So $\mathbf{S} = \mathbf{E}\times\mathbf{B}/\mu_0$ points along $-\hat{\mathbf{s}}$, i.e. **inwards**:

$$|S| = \frac{EB}{\mu_0} = \frac{E}{\mu_0}\cdot\mu_0\epsilon_0\frac{R}{2}\frac{\partial E}{\partial t} = \frac{\epsilon_0 R}{2}E\frac{\partial E}{\partial t}$$

We multiply by the side area $2\pi R d$:

$$P_{\text{in}} = \epsilon_0\pi R^2 d\,E\frac{\partial E}{\partial t} = \frac{d}{dt}\left(\frac{\epsilon_0E^2}{2}\cdot\pi R^2 d\right)$$

The bracket is the **field energy** ($\tfrac12\epsilon_0E^2$ per unit volume, times the volume). The energy the capacitor stores comes in from the **side**, through the gap, and not along the wires ([Poynting](deep.html?id=em-poynting)). It is the field picture of the $W = \tfrac12 CV^2$ we will meet in 3.09.

---

## 6. $\nabla\times\nabla\times$ → waves: a plane wave at 125 MHz

**The link.** In vacuum ($\rho = 0$, $\mathbf{J} = 0$) take the curl of Faraday's law and use the identity:

$$\nabla\times(\nabla\times\mathbf{E}) = \nabla(\nabla\cdot\mathbf{E}) - \nabla^2\mathbf{E}$$

The first term is zero by Gauss ($\nabla\cdot\mathbf{E} = 0$). The right-hand side of Faraday becomes, using Ampère–Maxwell:

$$-\frac{\partial}{\partial t}(\nabla\times\mathbf{B}) = -\mu_0\epsilon_0\frac{\partial^2\mathbf{E}}{\partial t^2}$$

So:

$$\nabla^2\mathbf{E} = \mu_0\epsilon_0\frac{\partial^2\mathbf{E}}{\partial t^2}$$

It is a wave equation with speed $1/\sqrt{\mu_0\epsilon_0}$. All four equations were needed, and the double-curl identity tied them together.

**Problem.** Try the solution $\mathbf{E} = E_0\cos(kz - \omega t)\,\hat{\mathbf{x}}$. (a) Find $\mathbf{B}$ from Faraday. (b) What does Ampère–Maxwell require? (c) Check both Gauss laws. (d) For VHF at 125 MHz with $E_0 = 1$ V/m, find $k$, $\lambda$, $B_0$ and the intensity.

**Solution.** (a) $\mathbf{E}$ has only an $x$ component and depends only on $z$, so all that remains of the curl is:

$$(\nabla\times\mathbf{E})_y = \frac{\partial E_x}{\partial z} = -kE_0\sin(kz - \omega t)$$

Faraday gives $\partial B_y/\partial t = kE_0\sin(kz - \omega t)$. Integrating in time:

$$\mathbf{B} = \frac{k}{\omega}E_0\cos(kz - \omega t)\,\hat{\mathbf{y}}$$

$\mathbf{B}$ is **perpendicular** to $\mathbf{E}$ and **in phase** with it.

(b) $(\nabla\times\mathbf{B})_x = -\partial B_y/\partial z = \frac{k^2}{\omega}E_0\sin(kz - \omega t)$. On the other side, $\mu_0\epsilon_0\,\partial E_x/\partial t = \mu_0\epsilon_0\,\omega E_0\sin(kz - \omega t)$. For these to be equal:

$$\frac{k^2}{\omega} = \mu_0\epsilon_0\omega \quad\Rightarrow\quad \frac{\omega}{k} = \frac{1}{\sqrt{\mu_0\epsilon_0}} = c, \qquad \frac{E_0}{B_0} = \frac{\omega}{k} = c$$

(c) $\nabla\cdot\mathbf{E} = \partial E_x/\partial x = 0$ ✓ and $\nabla\cdot\mathbf{B} = \partial B_y/\partial y = 0$ ✓. The wave is **transverse**: neither $\mathbf{E}$ nor $\mathbf{B}$ has a component along the direction of travel $z$. If you try $\mathbf{E} = E_0\cos(kz - \omega t)\hat{\mathbf{z}}$, Gauss gives $\nabla\cdot\mathbf{E} \neq 0$ with no charges: not allowed.

(d)

$$k = \frac{2\pi f}{c} = 2.62\ \text{rad/m}, \qquad \lambda = 2.40\ \text{m}, \qquad B_0 = \frac{E_0}{c} = 3.3\ \text{nT}$$

$$I = \frac{E_0^2}{2\mu_0c} = 1.3\ \text{mW/m}^2$$

A VHF signal that a receiver hears clearly usually has a field from μV/m to mV/m, i.e. one to six orders of magnitude below this example. The λ of 2.4 m is what makes a VHF [antenna](deep.html?id=em-antennas) about 60 cm long.

---

## Appendix: divergence, curl and Laplacian in curvilinear coordinates

**Cylindrical** $(s, \phi, z)$:

$$\nabla\cdot\mathbf{F} = \frac{1}{s}\frac{\partial}{\partial s}(sF_s) + \frac{1}{s}\frac{\partial F_\phi}{\partial\phi} + \frac{\partial F_z}{\partial z}$$

$$\nabla\times\mathbf{F} = \left(\frac{1}{s}\frac{\partial F_z}{\partial\phi} - \frac{\partial F_\phi}{\partial z}\right)\hat{\mathbf{s}} + \left(\frac{\partial F_s}{\partial z} - \frac{\partial F_z}{\partial s}\right)\hat{\boldsymbol{\phi}} + \frac{1}{s}\left(\frac{\partial(sF_\phi)}{\partial s} - \frac{\partial F_s}{\partial\phi}\right)\hat{\mathbf{z}}$$

$$\nabla^2 f = \frac{1}{s}\frac{\partial}{\partial s}\left(s\frac{\partial f}{\partial s}\right) + \frac{1}{s^2}\frac{\partial^2 f}{\partial\phi^2} + \frac{\partial^2 f}{\partial z^2}$$

**Spherical** $(r, \theta, \phi)$:

$$\nabla\cdot\mathbf{F} = \frac{1}{r^2}\frac{\partial}{\partial r}(r^2F_r) + \frac{1}{r\sin\theta}\frac{\partial}{\partial\theta}(\sin\theta\,F_\theta) + \frac{1}{r\sin\theta}\frac{\partial F_\phi}{\partial\phi}$$

$$\nabla^2 f = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial f}{\partial r}\right) + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta\frac{\partial f}{\partial\theta}\right) + \frac{1}{r^2\sin^2\theta}\frac{\partial^2 f}{\partial\phi^2}$$

The curl in spherical coordinates is on the inside cover of Griffiths. The examples here needed only the radial term of the divergence and the $z$ term of the cylindrical curl. That is the "secret" of symmetric problems: symmetry kills all the other terms.

---

**Further reading:**
- Griffiths ch. 2 (Gauss, potential), ch. 5 (Ampère), ch. 7 (Faraday, displacement current), ch. 9 (waves). The problems at the end of each chapter are the natural continuation of this extra.
- Schey, *Div, Grad, Curl, and All That*: each operator is "derived" from a physical problem, with worked exercises.
- Feynman, vol. II ch. 18 (*The Maxwell Equations*) and ch. 23 (cavities), for the field in a capacitor at high frequencies.
