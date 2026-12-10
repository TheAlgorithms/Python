# Explainer — electronics/electric_conductivity.py (R23-T044)

## Idea Behind the Code
In a material, electrical conductivity measures how easily charge carriers move under an electric field. It equals carrier concentration, elementary charge magnitude (1.6021e-19 C in this file), and carrier mobility:

sigma = n * q * mu

Passing 0 for one parameter solves for that quantity from the remaining two provided values.

## Diagram
        [ Two Known Quantities ]
         /          |           \
  conductivity  electron_conc   mobility
       (sigma)       (n)          (mu)
         \          |           /
          v         v          v
   sigma = n * q * mu  (q = 1.6021e-19 C)
                    |
        +-----------+-----------+
        |                       |
  Exactly one == 0?     Any value < 0 or
   -> solve missing     wrong zero count?
   -> return (name, val) -> raise ValueError

## Worked Example by Hand
Suppose conductivity = 0, electron_conc = 1600, mobility = 200, and q = 1.6021e-19:
1. One zero (conductivity == 0) and two non-zero values -> valid input.
2. No negative values -> valid input.
3. Solve for conductivity: 1600 * 1.6021e-19 * 200 = 5.12672e-14.
4. Return ('conductivity', 5.12672e-14).

## Experiment: Units Check & Three Solve-For Cases

| Solve-For Case | Unknown (0 input) | Formula Used | Units Check |
| --- | --- | --- | --- |
| 1. Conductivity | conductivity = 0 | sigma = n * q * mu | Output returned as float |
| 2. Electron Concentration | electron_conc = 0 | n = conductivity / (mobility * q) | Quotient of conductivity over mobility * charge |
| 3. Mobility | mobility = 0 | mu = conductivity / (electron_conc * q) | Quotient of conductivity over concentration * charge |

## Classmate Re-Derivation & Feedback
- Doctest re-derived: electric_conductivity(conductivity=0, electron_conc=1600, mobility=200) -> ('conductivity', 5.12672e-14).
- Classmate name & feedback: <add classmate's name and feedback after asking them to re-derive one doctest from this explainer>
