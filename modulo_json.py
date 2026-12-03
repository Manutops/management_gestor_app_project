from ast import mod

import modulo_funciones_app
import json
#función para guardar los inputs de los gastos en un archivo JSON
def guardar_gastos_input_en_json_existente(nombre_archivo):

    """
    Guarda los gastos ingresados por el usuario en un archivo JSON existente.

    Args:
        nombre_archivo (str): Nombre del archivo JSON donde se guardarán los gastos.

    Returns:
        None
    """
    while True:
        registro_gasto_input = input("¿Deseas registrar un nuevo gasto? (s/n): ").lower().strip()
        if registro_gasto_input == 'n':
            print("No se registró ningún gasto.")
            break  # Sale del bucle while si el usuario no desea registrar más gastos

        try:
            with open(nombre_archivo, 'r') as archivo:
                gastos_existentes = json.load(archivo)
        except FileNotFoundError:
            gastos_existentes = []


        if registro_gasto_input == 's':
            categoria = input("Ingrese la categoría del gasto: ")
            monto = float(input("Ingrese el monto del gasto: "))
            modulo_funciones_app.registrar_gasto(gastos_existentes, categoria, monto)
            print(f"Gasto registrado: {categoria} - ${monto: .2f}")

            with open(nombre_archivo, 'w') as archivo:
                json.dump(gastos_existentes, archivo, indent=4)
                print(f"Gastos guardados en {nombre_archivo}")
        else:
            print("No se registró ningún gasto.")





guardar_gastos_input_en_json_existente("gastos.json")












def listar_gastos_desde_json(nombre_archivo):
    """
    Lista los gastos almacenados en un archivo JSON.

    Args:
        nombre_archivo (str): Nombre del archivo JSON donde se encuentran los gastos.

    Returns:
        None
    """
    try:
        with open(nombre_archivo, 'r') as archivo:
            gastos = json.load(archivo)
            modulo_funciones_app.listar_gastos(gastos)
    except FileNotFoundError:
        print(f"No se encontró el archivo {nombre_archivo}.")
    except json.JSONDecodeError:
        print(f"El archivo {nombre_archivo} no contiene datos válidos.")


listar_gastos_desde_json("gastos.json")






def calcular_gastos_totales(nombre_archivo):
    """
    Calcula el total de los gastos almacenados en un archivo JSON.

    Args:
        nombre_archivo (str): Nombre del archivo JSON donde se encuentran los gastos.

    Returns:
        float: Total de los gastos.
    """
    try:
        with open(nombre_archivo, 'r') as archivo:
            gastos = json.load(archivo)
            total = modulo_funciones_app.calcular_total_gastos(gastos)
            print(f"Total de gastos: ${total: .2f}")
            return total
    except FileNotFoundError:
        print(f"No se encontró el archivo {nombre_archivo}.")
    except json.JSONDecodeError:
        print(f"El archivo {nombre_archivo} no contiene datos válidos.")
        return None

#duda: ¿como funciona la clausula json.jsondecodeerror?La cláusula `json.JSONDecodeError` se utiliza para manejar excepciones que ocurren cuando se intenta decodificar un archivo JSON que no contiene datos válidos. Por ejemplo, si el archivo JSON está vacío, tiene una sintaxis incorrecta o contiene datos que no se pueden interpretar como JSON


calcular_gastos_totales("gastos.json")

#duda: pq cuando pongo un breakpoint y empiezo a presionar f10 se salta a la siguiente función y no se queda en la misma linea? Esto puede ocurrir debido a cómo el depurador maneja las llamadas a funciones y la ejecución del código. Cuando presionas F10 (Step Over), el depurador ejecuta la línea actual y luego se mueve a la siguiente línea de código, incluso si esa línea está dentro de una función llamada. Si deseas permanecer dentro de la misma función y ver cómo se ejecuta línea por línea, puedes usar F11 (Step Into) para entrar en la función llamada y depurar su contenido.


def filtrar_Categorias(nombre_archivo, categoria):
    """
    Filtra los gastos por categoría desde un archivo JSON.

    Args:
        nombre_archivo (str): Nombre del archivo JSON donde se encuentran los gastos.
        categoria (str): Categoría por la cual se filtrarán los gastos.

    Returns:
        None
    """
    try:
        with open(nombre_archivo, 'r') as archivo:
            gastos = json.load(archivo)
            gastos_filtrados = modulo_funciones_app.filtrar_gastos_por_categoria(categoria, gastos)
            if gastos_filtrados:
                
                modulo_funciones_app.listar_gastos(gastos_filtrados)
            else:
                print(f"No se encontraron gastos con la categoría '{categoria}'.")
    except FileNotFoundError:
        print(f"No se encontró el archivo {nombre_archivo}.")
    except json.JSONDecodeError:
        print(f"El archivo {nombre_archivo} no contiene datos válidos.")


filtrar_Categorias("gastos.json", "Hogar")