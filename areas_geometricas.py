# areas_geometricas.py
# ----------------------------------------------------------
# Este módulo reúne las funciones para calcular áreas.
# Cada función recibe las medidas necesarias y devuelve
# el área calculada. No muestra mensajes por pantalla.
# ----------------------------------------------------------

import math  # Módulo estándar: permite utilizar math.pi.


def area_rectangulo(base, altura):
    """Devuelve el área de un rectángulo."""
    validar_medida(base, "la base")
    validar_medida(altura, "la altura")

    return base * altura


def area_cuadrado(lado):
    """Devuelve el área de un cuadrado."""
    validar_medida(lado, "el lado")

    return lado * lado


def area_circulo(radio):
    """Devuelve el área de un círculo."""
    validar_medida(radio, "el radio")

    return math.pi * radio**2


def validar_medida(valor, nombre="La medida"):

    # 1. Comprobar tipo de dato
    if not isinstance(valor, (int, float)):
        raise TypeError("Las medidas deben ser valores numéricos de tipo int o float.")

    # 2. Validacion de dato
    if valor <= 0:
        raise ValueError(f"{nombre} debe ser mayor que cero.")
