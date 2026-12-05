"""Módulo de validaciones."""

import re

EDAD_MINIMA_VOTO = 18

# Formato básico: usuario@dominio.extension
_PATRON_EMAIL = re.compile(
    r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}"
)


def puede_votar(edad):
    """Devuelve True si la edad es mayor o igual a 18."""
    return edad >= EDAD_MINIMA_VOTO


def es_palindromo(texto):
    """Devuelve True si el texto es palíndromo, ignorando espacios y mayúsculas."""
    limpio = texto.replace(" ", "").lower()
    return limpio == limpio[::-1]


def es_email_valido(email):
    """Devuelve True si el email tiene un formato básico válido."""
    return _PATRON_EMAIL.fullmatch(email.strip()) is not None