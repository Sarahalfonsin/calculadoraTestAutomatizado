import pytest
from calculadora import Calculadora

def test_sumar():
    calc = Calculadora()
    assert calc.sumar(2, 3) == 5
    assert calc.sumar(-1, 1) == 0
    assert calc.sumar(0, 0) == 0
    
def test_restar():
    calc = Calculadora()
    assert calc.restar(5, 3) == 2
    assert calc.restar(0, 1) == -1
    assert calc.restar(-1, -1) == 0
    
def test_multiplicar():
    calc = Calculadora()
    assert calc.multiplicar(2, 3) == 6

def test_dividir():
    calc = Calculadora()
    assert calc.dividir(6, 3) == 2
    assert calc.dividir(5, 2) == 2.5
    with pytest.raises(ValueError):
        calc.dividir(5, 0)
