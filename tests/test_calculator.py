# tests/test_calculator.py

from src.calculator import suma, resta


def test_suma_dos_numeros():
    resultado = suma(2, 3)
    assert resultado == 5


def test_resta_dos_numeros():
    resultado = resta(10, 4)
    assert resultado == 6
