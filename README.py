# Proyecto Funciones

Proyecto en Python que organiza funciones en módulos y las prueba desde un programa principal con menú.

## Estructura

```
proyecto_funciones/
├── matematicas.py    # Funciones matemáticas
├── validaciones.py   # Funciones de validación
├── main.py           # Programa principal (menú interactivo)
└── README.md         # Documentación
```

## Requisitos

Python 3.8 o superior. No requiere librerías externas.

## Ejecución

```bash
python main.py
```

## Funciones

### `matematicas.py`

| Función | Descripción | Ejemplo |
|---|---|---|
| `area_circulo(radio)` | Área de un círculo (π·r²) | `area_circulo(2)` → `12.566...` |
| `perimetro_circulo(radio)` | Perímetro de un círculo (2·π·r) | `perimetro_circulo(2)` → `12.566...` |
| `es_primo(n)` | `True` si `n` es primo | `es_primo(7)` → `True` |
| `factorial(n)` | Factorial de `n` | `factorial(5)` → `120` |

Un radio negativo o un factorial de número negativo lanzan `ValueError`.

### `validaciones.py`

| Función | Descripción | Ejemplo |
|---|---|---|
| `puede_votar(edad)` | `True` si la edad es ≥ 18 | `puede_votar(18)` → `True` |
| `es_palindromo(texto)` | `True` si es palíndromo (ignora espacios y mayúsculas) | `es_palindromo("Anita lava la tina")` → `True` |
| `es_email_valido(email)` | `True` si el email tiene formato básico válido | `es_email_valido("a@mail.com")` → `True` |

## Uso desde otro archivo

```python
import matematicas
import validaciones

print(matematicas.factorial(5))
print(validaciones.es_palindromo("Anita lava la tina"))
```