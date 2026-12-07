def mostrar_menu() -> None:
    print("\n--- SISTEMA DE GESTIÓN ---")
    print("1. Registrar elemento")
    print("2. Ver resumen")
    print("3. Salir")


def leer_entero_positivo(mensaje: str) -> int:
    # Repite la solicitud hasta obtener un número entero mayor que cero
    while True:
        valor_texto = input(mensaje).strip()
        if valor_texto.isdigit():
            numero = int(valor_texto)
            if numero > 0:
                return numero
        print("Entrada inválida. Ingresa un número entero mayor que 0.")


def main() -> None:
    registros: list[dict] = []

    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            nombre = input("Nombre del registro: ").strip()
            cantidad = leer_entero_positivo("Cantidad: ")

            # Aplica regla diferenciada según el volumen ingresado
            etiqueta = "Lote alto" if cantidad >= 10 else "Lote estándar"
            registros.append({"nombre": nombre, "cantidad": cantidad, "etiqueta": etiqueta})
            print("Registro guardado correctamente.")

        elif opcion == "2":
            if not registros:
                print("No hay registros todavía.")
            else:
                total_unidades = 0
                for item in registros:
                    total_unidades += item["cantidad"]
                    print(f"- {item['nombre']}: {item['cantidad']} ({item['etiqueta']})")
                print(f"Total de unidades: {total_unidades}")

        elif opcion == "3":
            print("Saliendo del programa...")
            break

        else:
            print("Opción no válida. Elige entre 1 y 3.")


if __name__ == "__main__":
    main()