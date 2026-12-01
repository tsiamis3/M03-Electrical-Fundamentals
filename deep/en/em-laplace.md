# Solving Laplace's equation with Python

An extra on electromagnetism beyond the classic examples, with physics and code. Textbooks solve the field only for symmetric shapes: spheres, cylinders, infinite planes. A real capacitor has edges, a static wick has a point, a connector has pins. Here we solve Laplace's equation **numerically**, for any shape, in fewer than 100 lines of Python, and we check the result against a case with an exact solution. You do not need it for the exam.

The code is in the repo: [`tools/em/laplace.py`](https://github.com/tsiamis3/M03-Electrical-Fundamentals/blob/main/tools/em/laplace.py). It needs only `numpy` and `matplotlib`, and runs with `python tools/em/laplace.py` in about a minute.

Sources: **Griffiths** §3.1, **Jackson** §1.9 and §1.13, **Press et al.**, *Numerical Recipes* (3rd ed.), ch. 20.

---

## 1. The physics: Laplace's equation and uniqueness

**Theory (Griffiths §3.1, Jackson §1.9).** Gauss's law in differential form and the relation $\mathbf{E} = -\nabla V$ ([Maxwell's equations](deep.html?id=maxwell), [L03 going deeper](deep.html?id=L03)) give **Poisson's** equation. In a region without charge it becomes **Laplace's** equation:

$$\nabla^2 V = -\frac{\rho}{\epsilon_0} \qquad\longrightarrow\qquad \nabla^2 V = \frac{\partial^2 V}{\partial x^2} + \frac{\partial^2 V}{\partial y^2} = 0$$

Two properties make a numerical solution possible:

- **Mean-value theorem.** The value of $V$ at a point equals the **average** of $V$ over any circle around it. Consequence: $V$ has no local maxima or minima inside the region. This is also why a charge cannot be held in stable equilibrium by electrostatic forces alone (Earnshaw's theorem).
- **Uniqueness theorem.** If we know $V$ on all the boundaries (conductors and the outer box), the solution inside is **one and only one**. Whatever method we use, if it satisfies the equation and the boundaries, we have found **the** solution.

---

## 2. From the equation to the grid

We divide space into a square grid of spacing $h$. From the Taylor expansion:

$$V(x \pm h) = V(x) \pm h V' + \frac{h^2}{2}V'' \pm \frac{h^3}{6}V''' + \dots$$

Adding the two, the odd terms drop out:

$$\frac{\partial^2 V}{\partial x^2} \approx \frac{V(x+h) - 2V(x) + V(x-h)}{h^2} + \mathcal{O}(h^2)$$

We do the same in $y$, set the sum to zero and solve for the central point:

$$V_{i,j} = \frac{1}{4}\left(V_{i+1,j} + V_{i-1,j} + V_{i,j+1} + V_{i,j-1}\right)$$

This is the mean-value theorem in discrete form. **Every free point is the average of its four neighbours.** The conductors are points with **fixed** $V$ that never change.

---

## 3. Iterative methods: Jacobi, Gauss–Seidel, SOR

We start from any initial guess, e.g. $V = 0$ everywhere except on the conductors, and **repeatedly replace** each point with the average of its neighbours, until nothing changes any more. The method is called **relaxation**: the grid "relaxes" towards equilibrium, like a membrane stretched over a bent hoop.

| Method | What it does | Iterations for an $N\times N$ grid |
| --- | --- | --- |
| **Jacobi** | every point takes the average of the **old** values | $\sim N^2$ |
| **Gauss–Seidel** | each point uses the values **already** updated | about half of Jacobi's |
| **SOR** | Gauss–Seidel, but the change is multiplied by $\omega$, $1 < \omega < 2$ | $\sim N$ |

SOR "predicts" that the solution will keep moving in the same direction and speeds it up. The optimal value for a square box is:

$$\omega_{\text{opt}} = \frac{2}{1 + \sin(\pi/N)} \approx \frac{2}{1 + \pi/N}$$

**Red and black points.** Gauss–Seidel by definition updates the points one by one, which is slow in Python. If we colour the grid like a chessboard, every red point has only black neighbours. So we can update **all** the red points at once with a single `numpy` operation, and then all the black ones. The result is exactly Gauss–Seidel, at the speed of vector operations.

---

## 4. The code

The solver is a class `LaplaceSolver`. It holds the array `V`, a "mask" `fixed` with the points of fixed potential, and the colouring `red`. Its heart is two methods.

The average of the four neighbours, for all interior points at once:

```python
def neighbour_average(self):
    """Average of the four neighbours of every interior point: the discrete form of ∇²V = 0."""
    V = self.V
    return 0.25 * (V[2:, 1:-1] + V[:-2, 1:-1] + V[1:-1, 2:] + V[1:-1, :-2])
```

The iteration, for Jacobi, Gauss–Seidel or SOR (without the docstring):

```python
def relax(self, method="sor", tol=1e-6, max_iter=200_000, omega=None):
    free = ~self.fixed[1:-1, 1:-1]
    scale = max(np.abs(self.V).max(), 1e-30)
    if method in ("jacobi", "gs"):
        omega = 1.0
    elif omega is None:
        omega = 2 / (1 + math.pi / max(self.nx, self.ny))
    inner = self.V[1:-1, 1:-1]          # a view: writing to it writes to self.V
    for it in range(1, max_iter + 1):
        if method == "jacobi":
            avg = self.neighbour_average()
            change = np.where(free, avg - inner, 0.0)
            inner += change
            delta = np.abs(change).max()
        else:                            # red points first, then black
            delta = 0.0
            for colour in (self.red, ~self.red):
                upd = free & colour
                avg = self.neighbour_average()
                change = omega * (avg[upd] - inner[upd])
                inner[upd] += change
                delta = max(delta, np.abs(change).max() if change.size else 0.0)
        if delta < tol * scale:
            return it
```

The geometry is defined with simple commands (`rectangle`, `disk`, `boundary`), and the results come out of two methods:

- `field()`: $\mathbf{E} = -\nabla V$ with central differences (`np.gradient`).
- `charge_inside()`: the charge per metre inside a rectangle, from Gauss's law, $Q' = \epsilon_0\oint \mathbf{E}\cdot\mathbf{n}\,dl$.

A complete usage example:

```python
s = LaplaceSolver(width=0.30, height=0.20, h=0.5e-3)    # grounded box 30 cm × 20 cm
s.rectangle(0.12, 0.18, 0.110, 0.1105, +50)               # top plate at +50 V
s.rectangle(0.12, 0.18, 0.0895, 0.090, -50)               # bottom plate at −50 V
sweeps = s.relax("sor", tol=1e-7)
Ex, Ey, E = s.field()
```

The geometry is two-dimensional: everything extends infinitely along the $z$ axis. The plates are strips, the "needle" is a blade, and the results are **per metre of length**.

---

## 5. Study 1: a capacitor with edge effects

Two plates 6 cm wide, 2 cm apart, at ±50 V, inside a grounded box. The formula from the lesson (3.09) ignores the edges: $C' = \epsilon_0 w/d$.

<figure><img src="assets/img/em/en/laplace-capacitor.svg" alt="Potential and field lines of a capacitor with edge effects"><figcaption>The potential (colour), the equipotentials (black) and the field lines (copper). Between the plates the field is uniform; at the edges it "bulges" outwards.</figcaption></figure>

**Result.**

| | $C'$ (pF/m) |
| --- | --- |
| Ideal capacitor $\epsilon_0 w/d$ | 26.6 |
| Numerical solution (1476 SOR sweeps) | 40.5 |
| Ratio | 1.52 |

The fringing fields add **52 %** capacitance. Palmer's approximate formula for strips gives:

$$\frac{C'}{\epsilon_0 w/d} \approx 1 + \frac{d}{\pi w}\left[1 + \ln\frac{2\pi w}{d}\right] = 1.42$$

The remaining difference is due to the grounded box, which "pulls" lines from the outer faces of the plates, and to the thickness of the plates. The formula $\epsilon_0 A/d$ holds only when $w \gg d$.

---

## 6. Study 2: validation and sharp points

Before trusting code, we check it on a problem with an **exact** solution. A grounded half-cylinder of radius $R$ on a grounded plane, in a uniform field $E_0$, has (in 2-D) the potential $V = E_0(\rho - R^2/\rho)\sin\phi$. The field above its top is:

$$E(y) = E_0\left(1 + \frac{R^2}{y^2}\right), \qquad E(R) = 2E_0$$

<figure><img src="assets/img/em/en/laplace-check.svg" alt="Numerical versus exact solution above a half-cylinder"><figcaption>The numerical solution (points) on top of the exact one (line). Only the first point, right on the surface, is off.</figcaption></figure>

From the second point on, the agreement is 1–2 %. The first point gives 2.29 $E_0$ instead of 1.91: the circle on a square grid is **staircased**, and every step is a small sharp point. This is a typical lesson in computational physics: **the solution is reliable a few $h$ away from the boundaries, and the boundaries need a finer grid.**

Then we put in a thin 20 mm blade, like a static wick ([L02 going deeper](deep.html?id=L02)):

<figure><img src="assets/img/em/en/laplace-tip.svg" alt="Field enhancement at a half-cylinder and at a blade"><figcaption>|E|/E₀ around the half-cylinder and the blade. On the blade the field concentrates at the tip.</figcaption></figure>

On the blade the field at the tip reaches at least **5 times** $E_0$, and the value is limited by the grid: the "point" is 1 mm wide. Real static wicks have fibres with radii of a few μm, so the enhancement reaches hundreds of times. That is why corona discharge starts at the wick in fields far weaker than 3 MV/m, and the charge leaves from there and not from the antenna.

---

## 7. Study 3: speed of convergence

A square $101\times101$ box with one side at 1 V and the others at 0. The exact value at the centre is **0.25 V**. The reason is symmetry: if all four sides were at 1 V, we would have 1 V everywhere, and by superposition each side contributes a quarter.

<figure><img src="assets/img/em/en/laplace-convergence.svg" alt="Convergence of Jacobi, Gauss–Seidel and SOR"><figcaption>The largest change per sweep. SOR converges fifty times faster.</figcaption></figure>

| Method | Sweeps until change $< 10^{-6}$ | $V$ at the centre |
| --- | --- | --- |
| Jacobi | 10 736 | 0.2480 |
| Gauss–Seidel | 6 071 | 0.2490 |
| SOR ($\omega = 1.94$) | **213** | **0.2500** |

Two observations:

1. The theory for SOR predicts about $N\ln(1/\text{tol})/2\pi \approx 220$ sweeps. We measured 213.
2. Jacobi and Gauss–Seidel **stopped before reaching** the correct value (0.248 and 0.249). They converge so slowly that the change per sweep fell below the criterion while the error was still 1 %. A stopping criterion based on "change" is dangerous for slow methods.

---

## 8. Things to try

- Change the spacing `h` in study 2 and watch how the first point above the circle changes: the error should shrink with $h$.
- Try SOR with $\omega$ = 1.5, 1.8, 1.99 and count the sweeps. Above $\omega_{\text{opt}}$ the method starts to oscillate.
- Put a **dielectric** between the plates. The equation becomes $\nabla\cdot(\epsilon\nabla V) = 0$, and the average becomes **weighted** by the $\epsilon$ of the neighbouring cells. The capacitance should rise by $\epsilon_r$ (3.09).
- Draw the cross-section of a connector with two pins and find where the field is largest. These are the spots where partial discharge will start first at altitude ([Paschen's law](deep.html?id=em-paschen)).

---

## 9. History

The finite-difference method for such problems was proposed by **Lewis Fry Richardson** in 1910. He calculated by hand the stresses inside a dam, and a few years later attempted the first numerical weather forecast. In the 1940s **Richard Southwell** taught "relaxation methods" carried out with paper and pencil by teams of computers, that is, people. SOR was put on a firm footing independently by **David Young**, in his 1950 Harvard doctoral thesis, and by **Stanley Frankel**, in the same year, just as the first electronic computers were appearing. Today the same problem is solved with multigrid or finite-element methods, but the idea of relaxation is still at their core.

---

**Further reading:**
- Griffiths §3.1 (Laplace's equation, mean-value theorem, uniqueness).
- Jackson §1.13 (the relaxation method for two-dimensional electrostatic problems).
- Press et al., *Numerical Recipes*, ch. 20 (partial differential equations, SOR, multigrid).
