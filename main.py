import modulo_funciones_app as app
import modulo_json as almacen


def main():
    gastos = almacen.leer_gastos_desde_json("gastos.json")          # tu función de leer el JSON (devuelve lista vacía si no existe)

    while True:
        print("\n1. Añadir  2. Listar  3. Total  4. Salir")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            monto = float(input("Monto: "))
            categoria = input("Categoría: ")
            #descripcion = input("Descripción: ")
            gastos = app.registrar_gasto( categoria, monto )
            almacen.guardar_gastos_en_json(gastos, "gastos.json")    # guarda tras cada cambio
        elif opcion == "2":
            for gasto in gastos:
                print(app.listar_gastos([gasto]))
        elif opcion == "3":
            print(app.calcular_total_gastos(gastos))
        elif opcion == "4":
            break
        else:
            print("Opción no válida")


if __name__ == "__main__":
    main()