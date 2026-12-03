import pytest

from calculadora import sumar,restar,multiplicar,dividir

def test_sumar():
    assert sumar(2,4) == 6

def test_restar():
    assert restar(5,3) == 2

def test_multiplicar():
    assert multiplicar(3,4) == 12

def test_dividir():
    assert dividir(8,4) == 2

def test_dividir_por_cero():
    with pytest.raises(ValueError, match="No se puede dividir por cero"):
        dividir(8, 0)
