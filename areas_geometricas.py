# areas_geometricas.py
# ----------------------------------------------------------
# Este módulo reúne las funciones para calcular áreas.
# Cada función recibe las medidas necesarias y devuelve
# el área calculada. No muestra mensajes por pantalla.
# ----------------------------------------------------------

import math  # Módulo estándar: permite utilizar math.pi.


def area_rectangulo(base, altura):
    """Devuelve el área de un rectángulo."""

    # 1. Comprobar tipo de dato
    if not (isinstance(base, (int, float)) and isinstance(altura, (int, float))):
        raise TypeError("Las medidas deben ser valores numéricos de tipo int o float.")

    # 2. Validacion de dato
    if (base <= 0 or altura <= 0):
        raise ValueError("No puede ser una medida cero o negativa")

    return base * altura


def area_cuadrado(lado):
    """Devuelve el área de un cuadrado."""
    # 1. Comprobar tipo de dato
    if not isinstance(lado, (int, float)):
        raise TypeError("Las medidas deben ser valores numéricos de tipo int o float.")

    # 2. Validacion de dato
    if lado <= 0:
        raise ValueError("No puede ser una medida cero o negativa")

    return lado * lado


def area_circulo(radio):
    """Devuelve el área de un círculo."""
    # 1. Comprobar tipo de dato
    if not isinstance(radio, (int, float)):
        raise TypeError("Las medidas deben ser valores numéricos de tipo int o float.")

    # 2. Validacion de dato
    if radio <= 0:
        raise ValueError("No puede ser una medida cero o negativa")
    
    return math.pi * radio**2


# En esta versión no se gestionan excepciones ni se validan
# valores negativos. Esa mejora se añadirá posteriormente.
