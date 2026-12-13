import pytest

from stem_lab.solvers import convert_speed, quadratic_roots, solve_projectile


def test_quadratic_two_real_roots():
    roots = quadratic_roots(1, -5, 6)
    assert roots == (3 + 0j, 2 + 0j)


def test_quadratic_complex_roots():
    roots = quadratic_roots(1, 2, 5)
    assert roots[0].imag == pytest.approx(2)
    assert roots[1].imag == pytest.approx(-2)


def test_quadratic_rejects_zero_a():
    with pytest.raises(ValueError, match="must not be zero"):
        quadratic_roots(0, 2, 1)


def test_projectile_at_45_degrees():
    result = solve_projectile(20, 45)
    assert result.time_of_flight_s == pytest.approx(2.884, abs=0.002)
    assert result.maximum_height_m == pytest.approx(10.197, abs=0.002)
    assert result.horizontal_range_m == pytest.approx(40.787, abs=0.002)


def test_projectile_rejects_invalid_angle():
    with pytest.raises(ValueError, match="between 0 and 90"):
        solve_projectile(20, 95)


def test_projectile_rejects_negative_speed():
    with pytest.raises(ValueError, match="zero or greater"):
        solve_projectile(-1, 45)


def test_speed_conversion_both_directions():
    assert convert_speed(10, "kmh") == pytest.approx(36)
    assert convert_speed(36, "ms") == pytest.approx(10)


def test_speed_conversion_rejects_unknown_unit():
    with pytest.raises(ValueError, match="to_unit"):
        convert_speed(10, "mph")
