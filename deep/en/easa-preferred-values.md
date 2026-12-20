# EASA 3.07 — Preferred values

The EASA syllabus (3.7 Resistance/resistor) asks for "Resistor colour code, values and tolerances, **preferred values**, wattage ratings". The notes have the heading but not the explanation. Test questions come only from the notes; this page is for the EASA exam.

## 1. Why there is no 50 Ω resistor

Resistors are not made in every value, but in **standard steps**: the **preferred values**. The most common series, **E12**, has 12 values in each decade:

**10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82** (times any power of ten: 4.7 Ω, 47 Ω, 470 Ω, 4.7 kΩ …)

## 2. How they fit the tolerance

Each value is about **20 % above** the previous one. With **± 10 %** tolerance, a 47 Ω resistor can be anywhere from 42.3 to 51.7 Ω and the next one, 56 Ω, from 50.4 to 61.6 Ω: the ranges almost touch. So twelve values cover the whole decade, and every resistor that comes off the production line belongs somewhere.

Tighter tolerances need more steps: **E24** for ± 5 % (24 values), **E96** for ± 1 %.

## 3. In practice

If a calculation gives 50 Ω, you choose the nearest preferred value, **47 Ω** or **56 Ω**, depending on whether a little more or a little less current matters more.

<details class="answers"><summary>Try it: which E12 value for 3 kΩ and for 7.5 kΩ?</summary>

3 kΩ → **2.7 kΩ** or **3.3 kΩ**. 7.5 kΩ → **6.8 kΩ** or **8.2 kΩ**.

</details>
