# Thomson's principle: current and minimum heat

An extra for anyone who wants to go deeper into DC circuits. You often hear that "current takes the path of least resistance". It does not: current flows through **every** path at once. But there is a correct statement behind the phrase, and it is more interesting: the current shares itself so that the total heat is the smallest possible. In [L08 going deeper](deep.html?id=L08) we saw this for two branches. Here we prove it for any network, use it on a bridge, and see where it stops working. You do not need it for the exam.

This Thomson is **William Thomson**, Lord Kelvin, not J.J. Thomson of the electron.

Sources: **Feynman**, *Lectures on Physics*, vol. II, ch. 19; **Doyle & Snell**, *Random Walks and Electric Networks* (free: arXiv math/0001057); **Jackson**, *Classical Electrodynamics*, 3rd ed., ch. 1.

| Course topic | Section here |
| --- | --- |
| Current divider, KCL (3.06) | 1, 2 |
| Wheatstone bridge (3.07) | 3, 4 |
| Power in resistors (3.08) | 1, 5 |
| Resistance of a conductor, earthing (3.07) | 6 |

---

## 1. Two branches: why sharing wins

**Theory.** A current $I$ reaches a node and divides between $R_1$ and $R_2$. KCL allows any split $I_1$, $I - I_1$. The heat per second is

$$P(I_1) = R_1I_1^2 + R_2(I-I_1)^2$$

At the minimum, $dP/dI_1 = 0$ gives $R_1I_1 = R_2(I-I_1)$: both branches have **the same voltage**. That is Kirchhoff's voltage law (KVL).

<figure><img src="assets/img/em/thomson-branches.svg" alt="A current of 4 A divides between R1 = 1 Ω and R2 = 3 Ω, connected in parallel between nodes A and B." style="max-width:460px"><figcaption>The 4 A arrive at node A and leave from B. How much goes through each branch?</figcaption></figure>

**Exercise.** $I = 4$ A, $R_1 = 1\ \Omega$, $R_2 = 3\ \Omega$. Find the heat if (a) all the current takes the "easy" path, (b) it splits in half, (c) it splits as it really does.

**Solution.**

| Split | $I_1$ | $I_2$ | $P$ |
| --- | --- | --- | --- |
| (a) all through $R_1$ | 4 A | 0 A | $1\times4^2 = 16$ W |
| (b) in half | 2 A | 2 A | $1\times2^2 + 3\times2^2 = 16$ W |
| (c) current divider | 3 A | 1 A | $1\times3^2 + 3\times1^2 = 12$ W |

The "path of least resistance" does not give the least heat. Heat goes with the **square** of the current, so crowding into one path is expensive. A little current through the hard path relieves the easy one.

<figure><img src="assets/img/em/en/thomson-split.svg" alt="Heat as a function of I1: a parabola with a minimum of 12 W at 3 A."><figcaption>Every point of the curve obeys KCL. Only the red one obeys KVL as well.</figcaption></figure>

**Why it matters for safety.** A faulty metal case has an earth connection of $0.5\ \Omega$, and a person of $2000\ \Omega$ touches it. The current does not "ignore" the person: they get about 1/4000 of the current in the earth wire. What protects them is that the earth connection keeps the voltage low and makes the fuse blow.

---

## 2. The proof for any network

**Theory (Doyle & Snell).** Let $I_k$ be the real currents in a resistor network, with a given current $I$ from A to B. Take any other split $J_k$ with the same $I$ that obeys KCL. The difference $c_k = J_k - I_k$ also obeys KCL, but nothing enters and nothing leaves: it is a current that only goes round **closed loops**. The heat of $J$ is

$$\sum_k R_kJ_k^2 = \sum_k R_kI_k^2 + 2\sum_k R_kI_k\,c_k + \sum_k R_kc_k^2$$

In the middle term, $R_kI_k = V_k$ is the real voltage drop across each resistor. Around every closed loop the voltage drops add up to zero (KVL), so $\sum_k V_kc_k = 0$. What is left is

$$P_J = P_{\text{real}} + \sum_k R_kc_k^2 \;\ge\; P_{\text{real}}$$

Any other split is the real one **plus a current circulating for nothing**, and that can only add heat. The minimum is unique.

**Check with the two branches.** In case (a) of section 1, $c = 1$ A, going down $R_1$ and up $R_2$. The extra heat is $(1+3)\times1^2 = 4$ W, and indeed $12 + 4 = 16$ W.

---

## 3. A bridge without KVL

**Theory.** An unbalanced bridge cannot be reduced with series and parallel steps. With Thomson's principle we write only KCL, and the minimisation gives the rest. At the minimum the heat is $P_{\min} = I^2R_{\text{eq}}$, so we also get the equivalent resistance.

<figure><img src="assets/img/em/thomson-bridge.svg" alt="Bridge between A and B: R1 = 100 Ω from A to C, R2 = 200 Ω from A to D, R3 = 300 Ω from C to B, R4 = 100 Ω from D to B, R5 = 50 Ω between C and D." style="max-width:480px"><figcaption>An unbalanced bridge: 1 A enters at A and leaves at B.</figcaption></figure>

**Exercise.** $R_1 = 100$, $R_2 = 200$, $R_3 = 300$, $R_4 = 100$, $R_5 = 50\ \Omega$ and $I = 1$ A. Find the currents and $R_{\text{eq}}$.

**Solution.** Unknowns: $x$, the current in $R_1$, and $y$, the current in $R_5$ from C to D. KCL gives the others: $1-x$ in $R_2$, $x-y$ in $R_3$, $1-x+y$ in $R_4$.

$$\begin{aligned} P ={}& 100x^2 + 200(1-x)^2 + 300(x-y)^2 \\ &+ 100(1-x+y)^2 + 50y^2 \end{aligned}$$

Setting the derivatives with respect to $x$ and $y$ to zero:

$$700x - 400y = 300, \qquad -400x + 450y = -100$$

$$x = \tfrac{19}{31} \approx 0.613\ \text{A}, \qquad y = \tfrac{10}{31} \approx 0.323\ \text{A}$$

$$P_{\min} \approx 148.4\ \text{W} \;\Rightarrow\; R_{\text{eq}} \approx 148.4\ \Omega$$

**Check.** There are two ways from A to D. Through C: $100\times0.613 + 50\times0.323 \approx 77.4$ V. Directly: $200\times0.387 \approx 77.4$ V. They agree, although we never wrote KVL. The two equations of the minimum **are** KVL for the two loops.

---

## 4. Bounds on the resistance without solving the circuit

**Theory.** Since the real current gives the minimum, **any** split we guess gives an $R_{\text{eq}}$ equal to or larger than the right one: an upper bound. There is also a twin statement, **Dirichlet's principle**: for a given **voltage**, the real node voltages minimise $\sum V_k^2/R_k$. If we guess voltages, we get a lower bound.

**Exercise.** Find two bounds for the bridge of section 3 using only series and parallel steps.

**Solution.** *Upper bound:* guess that no current flows in $R_5$, as if it were cut. Two branches of $400$ and $300\ \Omega$ are left:

$$R_{\text{eq}} \le \frac{400\times300}{700} \approx 171.4\ \Omega$$

*Lower bound:* guess that C and D have the same voltage, as if they were shorted together:

$$R_{\text{eq}} \ge \frac{100\times200}{300} + \frac{300\times100}{400} \approx 66.7 + 75 = 141.7\ \Omega$$

The right value, $148.4\ \Omega$, lies in between. This also gives **Rayleigh's** rule: if you cut a branch, the total resistance cannot go down, and if you short two points together, it cannot go up. It is a useful check in fault finding, when a reading looks "impossible".

---

## 5. Given current or given voltage?

The principle compares splits with the **same total current**. If you forget that, you reach the wrong conclusion.

**Exercise.** A $1\ \Omega$ resistor is fed (a) with a constant current of 4 A, (b) with a constant voltage of 3 V. We add $3\ \Omega$ in parallel. What happens to the power?

**Solution.** The resistance drops from $1$ to $0.75\ \Omega$.

| Source | Before | After |
| --- | --- | --- |
| (a) constant 4 A, $P = I^2R$ | 16 W | 12 W |
| (b) constant 3 V, $P = V^2/R$ | 9 W | 12 W |

At constant voltage, as on an aircraft bus, every new load **raises** the power. There is no contradiction: in (b) the total current changed, from 3 to 4 A, so we are not comparing splits of the same current.

---

## 6. From circuits to a continuous medium: how current spreads in the ground

**Theory.** In a volume of conductivity $\sigma$, the heat is $\int J^2/\sigma\,dV$ and KCL becomes $\nabla\cdot\mathbf{J} = 0$. We minimise with a Lagrange multiplier, which we call $-2\varphi$ at each point:

$$\delta\int\left[\frac{J^2}{\sigma} - 2\varphi\,\nabla\cdot\mathbf{J}\right]dV = 0$$

$$\frac{\mathbf{J}}{\sigma} + \nabla\varphi = 0 \;\Rightarrow\; \mathbf{J} = -\sigma\nabla\varphi = \sigma\mathbf{E}$$

Ohm's law comes out, and the **potential** has appeared as the multiplier that enforces conservation of charge.

**Exercise.** A hemispherical earth electrode of radius $a = 0.5$ m sits in soil with $\rho = 100\ \Omega\cdot\text{m}$. (a) Find its resistance. (b) What would it be if the current went down a column of the same radius, without spreading?

**Solution.** (a) The current spreads radially through hemispheres of area $2\pi r^2$:

$$R = \int_a^\infty \frac{\rho\,dr}{2\pi r^2} = \frac{\rho}{2\pi a} = \frac{100}{2\pi\times0.5} \approx 31.8\ \Omega$$

Half of this resistance lies between $a$ and $2a$, that is, in the first half metre around the electrode.

(b) A column has $\rho/(\pi a^2) \approx 127\ \Omega$ **for every metre** of length. It passes $31.8\ \Omega$ after only 25 cm, and keeps growing without limit. The current spreads because that produces the least heat. This is why soil, a poor conductor, can close a circuit even over kilometres: the resistance is mostly near the electrodes, not in the distance.

---

## 7. Where it does not hold

- **The current does not "know" the minimum.** When the switch closes, a little charge builds up wherever the flow does not match. Its field corrects the flow until the steady state is reached. The minimum describes the result, not the mechanism.
- **Non-linear components.** For a diode or a lamp the principle does not hold in this form. If the current of each component rises with its voltage, what is minimised is the sum of $\int V\,dI$. For resistors this is $\tfrac{1}{2}RI^2$, and we are back to Thomson.
- **Alternating current with $L$ and $C$.** Put a resistor in parallel with an ideal inductor. The least heat would be zero, with all the current in the inductor. In reality the current divides, because in AC the energy stored in the fields matters too.
- **Sources inside the branches.** With batteries inside the network the simple form has to be modified. Two unequal batteries in parallel have a circulating current ([L08 going deeper](deep.html?id=L08), section 3), which is anything but minimum heat.

**The electrostatic sibling.** A theorem about charges has the same name: if the total charge of each conductor is given, the arrangement that minimises the field energy is the one that makes every conductor an equipotential. It is problem 1.15 in Jackson. The mathematics is the same, with $\varepsilon_0E^2/2$ in place of $J^2/\sigma$.

---

**Further reading:**
- Feynman, *Lectures on Physics*, vol. II, ch. 19: minimum principles in physics.
- Doyle & Snell, *Random Walks and Electric Networks*: Thomson's principle, Rayleigh's rule and random walks.
- Jackson, ch. 1: the variational approach in electrostatics.
- On this site: [Solving Laplace's equation with Python](deep.html?id=em-laplace), where the same problem is solved numerically.
