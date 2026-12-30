from collections.abc import Callable


def midpoint_rk2(
    function: Callable[[float, float], float],
    y0: float,
    x0: float,
    xf: float,
    step_size: float,
) -> tuple[list[float], list[float]]:
    """Implement the midpoint method (RK2) for solving ODEs.

    https://math.libretexts.org/Bookshelves/Differential_Equations/A_First_Course_in_Differential_Equations_for_Scientists_and_Engineers_(Herman)/03%3A_Numerical_Solutions/3.04%3A_Runge-Kutta_Methods

    Parameters:
        function: The ODE as a function of x and y.
        y0: The initial value for y.
        x0: The initial value for x.
        xf: The end value for x.
        step_size: The step size.

    Returns:
        A tuple containing the x values and corresponding y values.

    >>> midpoint_rk2(lambda x, y: x + y, 1, 0, 1, 0.5)
    ([0, 0.5, 1.0], [1, 1.75, 3.28125])
    >>> midpoint_rk2(lambda x, y: y - x, 1, 0, 1, 0.5)
    ([0, 0.5, 1.0], [1, 1.5, 2.0])
    >>> midpoint_rk2(lambda x, y: x * y, 1, 0, 1, 0.5)
    ([0, 0.5, 1.0], [1, 1.125, 1.599609375])
    >>> midpoint_rk2(lambda x, y: y / x, 1, 1, 2, 0.5)
    ([1, 1.5, 2.0], [1, 1.5, 2.0])
    >>> round(midpoint_rk2(lambda x, y: y**x, 1, 0, 0.2, 0.1)[1][-1], 10)
    1.2023724508
    >>> [round(x, 1) for x in midpoint_rk2(lambda x, y: 0.0, 1, 0, 1, 0.3)[0]]
    [0, 0.3, 0.6, 0.9, 1]
    >>> midpoint_rk2(lambda x, y: x + y, 1, 0, 1, 0)
    Traceback (most recent call last):
    ...
    ValueError: step_size must be positive
    >>> midpoint_rk2(lambda x, y: x + y, 1, 1, 0, 0.5)
    Traceback (most recent call last):
    ...
    ValueError: xf must be greater than or equal to x0
    """
    if step_size <= 0:
        raise ValueError("step_size must be positive")
    if xf < x0:
        raise ValueError("xf must be greater than or equal to x0")

    x_values = [x0]
    y_values = [y0]

    while x_values[-1] < xf:
        x_current = x_values[-1]
        y_current = y_values[-1]
        x_next = min(x_current + step_size, xf)
        step = x_next - x_current
        if step <= 0:
            raise ValueError("step_size is too small to advance x")

        k1 = function(x_current, y_current)
        k2 = function(x_current + step / 2, y_current + step * k1 / 2)

        x_values.append(x_next)
        y_values.append(y_current + step * k2)

    return x_values, y_values


if __name__ == "__main__":
    import doctest

    doctest.testmod()
