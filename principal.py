# principal.py
# ----------------------------------------------------------
# Programa principal de calculadoraGeometrica.
# Presenta un menú, solicita las medidas y muestra el área.
# Los cálculos se realizan en el módulo areas_geometricas.
# ----------------------------------------------------------

import areas_geometricas as ag  # Importamos nuestro módulo propio.


def mostrar_menu():
    """Muestra por pantalla las opciones disponibles."""
    print("\n===== CALCULADORA GEOMÉTRICA =====")
    print("1. Calcular área de un rectángulo")
    print("2. Calcular área de un cuadrado")
    print("3. Calcular área de un círculo")
    print("0. Salir\n")


def main():
    """Controla el flujo principal de la aplicación."""

    # El menú se repite mientras no se elija la opción 0.
    while True:
        mostrar_menu()

        # input() obtiene texto; int() lo convierte a entero.
        try:
            opcion = int(input("Selecciona una opción: "))
        except ValueError:
            print("Error: debes introducir un número entero.")
            continue  # Vuelve al inicio del bucle while.

        if opcion == 1:
            # Solicitamos las dos dimensiones del rectángulo.
            try:
                base = float(input("Introduce la base: "))
                altura = float(input("Introduce la altura: "))
                print()
            except ValueError:
                print()
                print("Error: debes introducir valores numéricos.")
            # Si no hay error
            else:
                # Realizamos el calculo del área y mostramos el resultado.
                try:
                    resultado = ag.area_rectangulo(base, altura)
                except (TypeError, ValueError) as e:
                    print(f"Error: {e}")
                else:
                    print(f"El área del rectángulo es: {resultado:.2f}")

        elif opcion == 2:
            # Para el cuadrado solo necesitamos conocer el lado.
            try:
                lado = float(input("Introduce el lado: "))
                print()
            except ValueError:
                print()
                print("Error: debes introducir valores numéricos.")
            else:
                # Calculo si todo fue bien
                try:
                    resultado = ag.area_cuadrado(lado)
                except (TypeError, ValueError) as e:
                    print(f"Error: {e}")
                else:
                    print(f"El área del cuadrado es: {resultado:.2f}")

        elif opcion == 3:
            # Para el círculo solicitamos el radio.
            try:
                radio = float(input("Introduce el radio: "))
                print()
            except ValueError:
                print()
                print("Error: debes introducir valores numéricos.")
            else:
                try:
                    resultado = ag.area_circulo(radio)
                except (TypeError, ValueError) as e:
                    print(f"Error: {e}")
                else:
                    print(f"El área del círculo es: {resultado:.2f}")

        elif opcion == 0:
            print()
            print("Gracias por utilizar la calculadora. ¡Hasta pronto!")
            break  # Finaliza el bucle while.

        else:
            print()
            print("Opción no reconocida. Selecciona 0, 1, 2 o 3.")


# Este condicional comprueba cómo se está ejecutando el archivo.
# Si se ejecuta directamente, se llama a main().
# Si se importa desde otro archivo, main() no se ejecuta solo.
if __name__ == "__main__":
    main()
