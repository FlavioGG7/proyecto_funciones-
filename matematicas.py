"""Módulo de funciones matemáticas."""

import math


def area_circulo(radio):
    """Devuelve el área de un círculo: π · r²."""
    if radio < 0:
        raise ValueError("El radio no puede ser negativo.")
    return math.pi * radio ** 2


def perimetro_circulo(radio):
    """Devuelve el perímetro (circunferencia) de un círculo: 2 · π · r."""
    if radio < 0:
        raise ValueError("El radio no puede ser negativo.")
    return 2 * math.pi * radio


def es_primo(n):
    """Devuelve True si n es un número primo, False en caso contrario."""
    if not isinstance(n, int):
        raise TypeError("n debe ser un número entero.")
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for divisor in range(3, math.isqrt(n) + 1, 2):
        if n % divisor == 0:
            return False
    return True


def factorial(n):
    """Devuelve el factorial de n (n!)."""
    if not isinstance(n, int):
        raise TypeError("n debe ser un número entero.")
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos.")
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado