# Magnetism as relativistic electricity

An extra on electromagnetism beyond the classic examples. In Module 3, electricity and magnetism are taught in different chapters (3.02 and 3.10), as if they were two different forces. They are not. Take only Coulomb's law and special relativity, and magnetism **comes out on its own**. The magnetic force is the electric force seen from a moving frame. You do not need it for the exam.

Sources: **Purcell & Morin**, *Electricity and Magnetism* (3rd ed.), ch. 5; **Feynman** vol. II §13-6; **Jackson** ch. 11.

---

## 1. A wire and a moving charge

**Theory (Purcell & Morin ch. 5).** Take a straight wire. Its positive ions are at rest, with linear charge density $+\lambda_0$. The electrons move with velocity $v$ and have density $-\lambda_0$. The wire is **neutral** and carries a current $I = \lambda_0 v$. A charge $q$ moves parallel to the wire, with the same velocity $v$, at distance $r$.

**In the lab frame:** the wire is neutral, so there is no electric force. There is, however, a magnetic one:

$$F = q\,v\,B = q\,v\,\frac{\mu_0 I}{2\pi r}$$

**In the frame of the charge $q$:** $q$ is at rest, so it **cannot** feel a magnetic force. But the force must exist here too, because physics cannot depend on who is looking. Where does it come from?

<figure><img src="assets/img/em/en/relativity.svg" alt="Charge densities in a wire in two reference frames"><figcaption>Top: in the lab the + and − have the same density. Bottom: in the frame of the charge the ions move and contract (denser), while the electrons are at rest and spread out. The wire looks positively charged.</figcaption></figure>

In the frame of $q$:
- the **ions** move with $-v$, so their spacings **contract** by $\gamma = 1/\sqrt{1 - v^2/c^2}$: density $+\gamma\lambda_0$.
- the **electrons** are at rest. In the lab they were contracted, so in their own frame they are **more spread out**: density $-\lambda_0/\gamma$.

The wire now has a net charge:

$$\lambda' = \gamma\lambda_0 - \frac{\lambda_0}{\gamma} = \lambda_0\,\gamma\,\frac{v^2}{c^2}$$

and produces an **electric** field $E' = \lambda'/(2\pi\epsilon_0 r)$. The force on the stationary $q$ is $F' = qE'$. If we transform the force back to the lab ($F = F'/\gamma$) and use $c^2 = 1/(\mu_0\epsilon_0)$:

$$F = \frac{q\,\lambda_0 v^2}{2\pi\epsilon_0 c^2 r} = q\,v\,\frac{\mu_0 (\lambda_0 v)}{2\pi r} = q\,v\,\frac{\mu_0 I}{2\pi r}$$

This is **exactly** the magnetic force. What is called magnetism in one frame is electricity in another.

---

## 2. How can a $v^2/c^2$ effect matter?

**Exercise.** A copper wire of 1 mm² cross-section carries 1 A. (a) Find the drift velocity and $v^2/c^2$. (b) Find the linear density $\lambda_0$ of the conduction electrons and the net charge $\lambda'$ in the frame of a charge moving at $v$. (c) Compare $E'$ at 1 cm with the lab's $vB$.

**Solution.** (a) With $n = 8.5\times10^{28}$ m⁻³ (L01 going deeper):

$$v = \frac{I}{neA} \approx 7.4\times10^{-5}\ \text{m/s}, \qquad \frac{v^2}{c^2} \approx 6\times10^{-26}$$

(b)

$$\lambda_0 = neA = 8.5\times10^{28}\times1.6\times10^{-19}\times10^{-6} \approx 1.4\times10^4\ \text{C/m}, \qquad \lambda' = \lambda_0\frac{v^2}{c^2} \approx 8\times10^{-22}\ \text{C/m}$$

(c)

$$E' = \frac{\lambda'}{2\pi\epsilon_0 r} \approx 1.47\times10^{-9}\ \text{V/m}, \qquad vB = v\,\frac{\mu_0 I}{2\pi r} \approx 1.47\times10^{-9}\ \text{V/m}$$

The two values are the same. $v^2/c^2$ is absurdly small, $10^{-26}$, but it multiplies an **enormous** charge: 14 000 C in every metre of wire, normally cancelled perfectly by the ions. The magnetic force is a tiny asymmetry on top of an enormous balance. We saw the same in L02 going deeper: the electric force is $10^{42}$ times stronger than gravity, so even a $10^{-26}$ fraction of it remains noticeable.

---

## 3. The force between two wires and the old ampere

**Exercise.** Two parallel wires 1 m apart each carry 1 A. What force per metre do they exert on each other?

**Solution.**

$$\frac{F}{L} = \frac{\mu_0 I_1 I_2}{2\pi d} = 2\times10^{-7}\ \text{N/m}$$

Until 2019 this **was the definition of the ampere**: the current that, in two parallel wires 1 m apart, gives a force of $2\times10^{-7}$ N per metre. Since 2019 the ampere is defined by the charge of the electron (L03 going deeper). Seen through this extra, the old definition measured a relativistic correction to Coulomb's law.

---

## 4. History

**Einstein's** 1905 paper on special relativity is titled *On the Electrodynamics of Moving Bodies* and starts from exactly this kind of paradox. A magnet and a conductor in relative motion give the same current. The theory of the time, however, explained it in two completely different ways, depending on which of the two was moving. To Einstein, this asymmetry could not be real. **Edward Purcell** made the derivation above the basis of teaching magnetism in the Berkeley Physics Course (1965). It was one of the first times magnetism was taught to first-year students **as** a consequence of relativity.

---

**Further reading:**
- Purcell & Morin, *Electricity and Magnetism*, ch. 5: the most beautiful presentation.
- Feynman, vol. II §13-6 (*The relativity of magnetic and electric fields*), free at feynmanlectures.caltech.edu.
- Jackson ch. 11 (special relativity and the transformation of fields).
