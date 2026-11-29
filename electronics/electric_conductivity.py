from __future__ import annotations

"""Electrical conductivity calculations using sigma = n * q * mu.

Summary:
    Electrical conductivity (sigma) relates charge carrier concentration (n),
    elementary charge magnitude (q = 1.6021e-19 C), and carrier mobility (mu)
    through sigma = n * q * mu. Passing 0 for one parameter solves for that
    quantity from the remaining two provided values.

Quantities and units:
    - conductivity (sigma): siemens per meter (S/m) in SI units (passed as float)
    - electron_conc (n): carrier number density per unit volume (m^-3 in SI units)
    - mobility (mu): carrier drift mobility (m^2/(V*s) in SI units)
    - ELECTRON_CHARGE (q): elementary charge constant in coulombs (C)

Reference:
    https://en.wikipedia.org/wiki/Electrical_resistivity_and_conductivity
"""


ELECTRON_CHARGE = 1.6021e-19  # units = C


def electric_conductivity(
    conductivity: float,
    electron_conc: float,
    mobility: float,
) -> tuple[str, float]:
    """
    This function can calculate any one of the three -
    1. Conductivity
    2. Electron Concentration
    3. Electron Mobility
    This is calculated from the other two provided values
    Examples -
    >>> electric_conductivity(conductivity=25, electron_conc=100, mobility=0)
    ('mobility', 1.5604519068722301e+18)
    >>> electric_conductivity(conductivity=0, electron_conc=1600, mobility=200)
    ('conductivity', 5.12672e-14)
    >>> electric_conductivity(conductivity=1000, electron_conc=0, mobility=1200)
    ('electron_conc', 5.201506356240767e+18)
    >>> electric_conductivity(conductivity=-10, electron_conc=100, mobility=0)
    Traceback (most recent call last):
        ...
    ValueError: Conductivity cannot be negative
    >>> electric_conductivity(conductivity=50, electron_conc=-10, mobility=0)
    Traceback (most recent call last):
        ...
    ValueError: Electron concentration cannot be negative
    >>> electric_conductivity(conductivity=50, electron_conc=0, mobility=-10)
    Traceback (most recent call last):
        ...
    ValueError: mobility cannot be negative
    >>> electric_conductivity(conductivity=50, electron_conc=0, mobility=0)
    Traceback (most recent call last):
        ...
    ValueError: You cannot supply more or less than 2 values
    >>> electric_conductivity(conductivity=50, electron_conc=200, mobility=300)
    Traceback (most recent call last):
        ...
    ValueError: You cannot supply more or less than 2 values
    """
    if (conductivity, electron_conc, mobility).count(0) != 1:
        raise ValueError("You cannot supply more or less than 2 values")
    if conductivity < 0:
        raise ValueError("Conductivity cannot be negative")
    if electron_conc < 0:
        raise ValueError("Electron concentration cannot be negative")
    if mobility < 0:
        raise ValueError("mobility cannot be negative")
    if conductivity == 0:
        return (
            "conductivity",
            mobility * electron_conc * ELECTRON_CHARGE,
        )
    elif electron_conc == 0:
        return (
            "electron_conc",
            conductivity / (mobility * ELECTRON_CHARGE),
        )
    else:
        return (
            "mobility",
            conductivity / (electron_conc * ELECTRON_CHARGE),
        )


if __name__ == "__main__":
    import doctest

    doctest.testmod()
