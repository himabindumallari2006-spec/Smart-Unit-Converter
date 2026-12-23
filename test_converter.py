
import pytest

from converter import (
    convert_length,
    convert_weight,
    convert_temperature
)


def test_km_to_m():
    assert convert_length(1, "km", "m") == 1000


def test_m_to_cm():
    assert convert_length(1, "m", "cm") == 100


def test_kg_to_g():
    assert convert_weight(1, "kg", "g") == 1000


def test_lb_to_kg():
    assert convert_weight(1, "lb", "kg") == pytest.approx(0.45359237)


def test_celsius_to_fahrenheit():
    assert convert_temperature(100, "c", "f") == pytest.approx(212)


def test_celsius_to_kelvin():
    assert convert_temperature(0, "c", "k") == pytest.approx(273.15)


def test_temperature_below_absolute_zero():
    with pytest.raises(ValueError):
        convert_temperature(-274, "c", "k")


def test_unknown_length_unit():
    with pytest.raises(ValueError):
        convert_length(10, "mile", "km")
