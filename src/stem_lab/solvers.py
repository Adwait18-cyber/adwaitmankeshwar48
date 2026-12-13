"""Validated, SI-unit solvers for introductory STEM practice."""

from cmath import sqrt
from dataclasses import dataclass
from math import isfinite, radians, sin


def _finite_number(value: float, name: str) -> float:
    """Return a finite float or raise a useful ValueError."""
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{name} must be a number") from exc
    if not isfinite(number):
        raise ValueError(f"{name} must be finite")
    return number


def quadratic_roots(a: float, b: float, c: float) -> tuple[complex, complex]:
    """Return both roots of ax² + bx + c = 0, including complex roots."""
    a_value = _finite_number(a, "a")
    b_value = _finite_number(b, "b")
    c_value = _finite_number(c, "c")

    if a_value == 0:
        raise ValueError("a must not be zero for a quadratic equation")

    discriminant = b_value**2 - 4 * a_value * c_value
    root = sqrt(discriminant)
    denominator = 2 * a_value
    return (
        (-b_value + root) / denominator,
        (-b_value - root) / denominator,
    )


@dataclass(frozen=True)
class ProjectileResult:
    """Ideal projectile-motion results in SI units."""

    time_of_flight_s: float
    maximum_height_m: float
    horizontal_range_m: float


def solve_projectile(
    speed_m_s: float,
    angle_degrees: float,
    gravity_m_s2: float = 9.80665,
) -> ProjectileResult:
    """Calculate ideal projectile motion for equal launch and landing heights."""
    speed = _finite_number(speed_m_s, "speed_m_s")
    angle = _finite_number(angle_degrees, "angle_degrees")
    gravity = _finite_number(gravity_m_s2, "gravity_m_s2")

    if speed < 0:
        raise ValueError("speed_m_s must be zero or greater")
    if not 0 <= angle <= 90:
        raise ValueError("angle_degrees must be between 0 and 90")
    if gravity <= 0:
        raise ValueError("gravity_m_s2 must be greater than zero")

    theta = radians(angle)
    vertical_speed = speed * sin(theta)
    time_of_flight = 2 * vertical_speed / gravity
    maximum_height = vertical_speed**2 / (2 * gravity)
    horizontal_range = (
        speed**2 * sin(2 * theta) / gravity
    )

    return ProjectileResult(
        time_of_flight_s=time_of_flight,
        maximum_height_m=maximum_height,
        horizontal_range_m=horizontal_range,
    )


def convert_speed(value: float, to_unit: str) -> float:
    """Convert speed from m/s to km/h or km/h to m/s."""
    speed = _finite_number(value, "value")
    if speed < 0:
        raise ValueError("speed must be zero or greater")

    unit = to_unit.strip().lower()
    if unit == "kmh":
        return speed * 3.6
    if unit == "ms":
        return speed / 3.6
    raise ValueError("to_unit must be 'kmh' or 'ms'")
