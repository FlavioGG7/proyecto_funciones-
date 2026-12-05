"""Programa principal: menú para probar las funciones de los módulos."""

import matematicas
import validaciones


def pedir_numero(mensaje, tipo=float):
    """Pide un número al usuario hasta que escriba uno válido."""
    while True:
        try:
            return tipo(input(mensaje))
        except ValueError:
            print("Entrada no válida, intenta de nuevo.")


def mostrar_menu():
    print("\n===== MENÚ =====")
    print("1. Área de un círculo")
    print("2. Perímetro de un círculo")
    print("3. ¿Es primo?")
    print("4. Factorial")
    print("5. ¿Puede votar?")
    print("6. ¿Es palíndromo?")
    print("7. ¿Email válido?")
    print("0. Salir")


def main():
    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()

        try:
            if opcion == "1":
                r = pedir_numero("Radio (EN CM): ")
                print(f"Área: {matematicas.area_circulo(r):.2f} cm²")
            elif opcion == "2":
                r = pedir_numero("Radio (EN CM): ")
                print(f"Perímetro: {matematicas.perimetro_circulo(r):.2f} cm")
            elif opcion == "3":
                n = pedir_numero("Número: ", int)
                print("Es primo" if matematicas.es_primo(n) else "No es primo")
            elif opcion == "4":
                n = pedir_numero("Número: ", int)
                print(f"{n}! = {matematicas.factorial(n)}")
            elif opcion == "5":
                edad = pedir_numero("Edad: ", int)
                print("Puede votar" if validaciones.puede_votar(edad) else "No puede votar")
            elif opcion == "6":
                texto = input("Texto: ")
                print("Es palíndromo" if validaciones.es_palindromo(texto) else "No es palíndromo")
            elif opcion == "7":
                email = input("Email: ")
                print("Email válido" if validaciones.es_email_valido(email) else "Email no válido")
            elif opcion == "0":
                print("¡Hasta luego!")
                break
            else:
                print("Opción no válida.")
        except (ValueError, TypeError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()