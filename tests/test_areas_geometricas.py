import math

from areas_geometricas import area_rectangulo, area_cuadrado, area_circulo
import pytest


######################## TEST CORRECTOS ###################################
def test_area_rectangulo_correcta():
    assert area_rectangulo(1, 1) == 1
    assert area_rectangulo(2, 5) == 10


def test_area_cuadrado_correcta():
    assert area_cuadrado(1) == 1
    assert area_cuadrado(2) == 4


def test_area_circulo_correcta():
    assert area_circulo(1) == pytest.approx(math.pi)
    assert area_circulo(2) == pytest.approx(math.pi * (2**2))


######################## TEST TIPOS INCORRECTOS ############################
def test_area_rectangulo_tipo_incorrecto_parametro1():
    with pytest.raises(TypeError, match="int o float"):
        area_rectangulo("a", 5)


def test_area_rectangulo_tipo_incorrecto_parametro2():
    with pytest.raises(TypeError, match="int o float"):
        area_rectangulo(5, "b")


def test_area_rectangulo_tipo_incorrecto_ambos():
    with pytest.raises(TypeError, match="int o float"):
        area_rectangulo("a", "b")


def test_area_cuadrado_tipo_incorrecto():
    with pytest.raises(TypeError, match="int o float"):
        area_cuadrado("a")


def test_area_circulo_tipo_incorrecto():
    with pytest.raises(TypeError, match="int o float"):
        area_circulo("a")


######################## TEST VALORES INCORRECTOS #########################
# Casos limite
def test_area_rectangulo_valor_cero_parametro1():
    with pytest.raises(ValueError, match="cero"):
        area_rectangulo(0, 5)


def test_area_rectangulo_valor_cero_parametro2():
    with pytest.raises(ValueError, match="cero"):
        area_rectangulo(5, 0)


def test_area_rectangulo_valor_cero_ambos():
    with pytest.raises(ValueError, match="cero"):
        area_rectangulo(0, 0)


def test_area_cuadrado_valor_cero():
    with pytest.raises(ValueError, match="cero"):
        area_cuadrado(0)


def test_area_circulo_valor_cero():
    with pytest.raises(ValueError, match="cero"):
        area_circulo(0)


# Casos negativos
def test_area_rectangulo_valor_negativo_parametro1():
    with pytest.raises(ValueError, match="cero"):
        area_rectangulo(-5, 5)


def test_area_rectangulo_valor_negativo_parametro2():
    with pytest.raises(ValueError, match="cero"):
        area_rectangulo(5, -5)


def test_area_rectangulo_valor_negativo_ambos():
    with pytest.raises(ValueError, match="cero"):
        area_rectangulo(-5, -5)


def test_area_cuadrado_valor_negativo():
    with pytest.raises(ValueError, match="cero"):
        area_cuadrado(-5)


def test_area_circulo_valor_negativo():
    with pytest.raises(ValueError, match="cero"):
        area_circulo(-5)
