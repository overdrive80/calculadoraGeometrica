# areas_geometricas.py
# ----------------------------------------------------------
# Este módulo reúne las funciones para calcular áreas.
# Cada función recibe las medidas necesarias y devuelve
# el área calculada. No muestra mensajes por pantalla.
# ----------------------------------------------------------

import math  # Módulo estándar: permite utilizar math.pi.


def area_rectangulo(base, altura):
    """Devuelve el área de un rectángulo."""
    validarMedida(base)
    validarMedida(altura)

    return base * altura


def area_cuadrado(lado):
    """Devuelve el área de un cuadrado."""
    validarMedida(lado)

    return lado * lado


def area_circulo(radio):
    """Devuelve el área de un círculo."""
    validarMedida(radio)

    return math.pi * radio**2


def validarMedida(valor):

    # 1. Comprobar tipo de dato
    if not isinstance(valor, (int, float)):
        raise TypeError("Las medidas deben ser valores numéricos de tipo int o float.")

    # 2. Validacion de dato
    if valor <= 0:
        raise ValueError("No puede ser una medida cero o negativa")
