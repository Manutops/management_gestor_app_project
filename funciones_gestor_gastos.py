
import json

gastos = []

#funcion para registrar un gasto
def registrar_gasto(gastos, categoria, monto):
    """
    Registra un gasto en la lista de gastos.

    Args:
        gastos (list): Lista de gastos existentes.
        categoria (str): Categoría del gasto.
        monto (float): Monto del gasto.

    Returns:
        el print de Gastos
    """
    gasto = {
        'categoria': categoria,
        'monto': monto
    }
    gastos.append(gasto)

    

    #print(f"Gasto registrado: {categoria} - ${monto: .3f}")
    #dudas:
    '''- que significa " :.2f " en el print: :2f significa que el número se formateará como
      un número de punto flotante con 2 decimales. Por ejemplo, si monto es 50.75, se imprimirá
        como $50.75. Si monto fuera 50, se imprimiría como $50.00. 
'''
    
    

(registrar_gasto(gastos, "Alimentos", 50.75))
(registrar_gasto(gastos, "Transporte", 20.00))
(registrar_gasto(gastos, "Entretenimiento", 15.50))
(registrar_gasto(gastos, "Salud", 30.25))
registrar_gasto(gastos, "Servicios", 45.00)
registrar_gasto(gastos, "Hogar", 150.00)
(registrar_gasto(gastos, "Educación", 100.00))
(registrar_gasto(gastos, "Ropa", 75.00))
(registrar_gasto(gastos, "Viajes", 200.00))
(registrar_gasto(gastos, "Hogar", 60.00))


#print(gastos)  # Muestra la lista completa de gastos registrados

#funcion para listar los gastos registrados
def listar_gastos():
    """
    Lista todos los gastos registrados.

    Returns:
        None
    """
    if not gastos:
        print("No hay gastos registrados.")
        return

    print("Gastos registrados:")
    for gasto in gastos:
        '''Imprime la información de cada gasto 
        en un formato legible. Cuando uno trabaja con diccionarios dentro de listas,
          se puede acceder a los valores de las claves utilizando 
          la sintaxis gasto['clave'].'''
        print(f"Categoría: {gasto['categoria']}, Monto: ${gasto['monto']: .2f}")


listar_gastos()  # Llama a la función para listar los gastos registrados


#funcion para calcular el total de los gastos registrados
def calcular_total_gastos():
    """
    Calcula el total de los gastos registrados.

    Returns:
        float: Total de los gastos.
    """
    total = sum(gasto['monto'] for gasto in gastos)
    return total

print(f"Total de gastos: ${calcular_total_gastos(): .2f}")  # Muestra el total de los gastos registrados


def eliminar_gasto(categoria):
    """
    Elimina un gasto de la lista de gastos según la categoría.

    Args:
        categoria (str): Categoría del gasto a eliminar.

    Returns:
        None
    """
    for gasto in gastos:
        if gasto['categoria'] == categoria:
            gastos.remove(gasto)
            print(f"Gasto eliminado: {categoria}")
            return

    print(f"No se encontró ningún gasto con la categoría: {categoria}")
    #dudas: ¿porque no se coloca el else? 
    '''el else no es necesario en este caso porque si se 
    encuentra un gasto con la categoría especificada, la función
     termina con un return después de eliminar el gasto y mostrar el
       mensaje de confirmación. Si no se encuentra ningún gasto con
         esa categoría, el bucle for termina y se ejecuta el print que indica
          que no se encontró ningún gasto. Por lo tanto, no es necesario
            un else explícito.  '''

#eliminar_gasto("Transporte")  # Llama a la función para eliminar un gasto por categoría

#listar_gastos()  # Llama a la función para listar los gastos registrados después de eliminar uno


def eliminar_gasto_por_monto_y_categoria(monto, categoria):
    """
    Elimina un gasto de la lista de gastos según el monto y la categoría.

    Args:
        monto (float): Monto del gasto a eliminar.
        categoria (str): Categoría del gasto a eliminar.

    Returns:
        None
    """
    for gasto in gastos:
        if gasto['monto'] == monto and gasto['categoria'] == categoria:
            gastos.remove(gasto)
            print(f"Gasto eliminado: {categoria} - ${monto: .2f}")
            return

    print(f"No se encontró ningún gasto con la categoría: {categoria} y el monto: ${monto: .2f}")

#eliminar_gasto_por_monto_y_categoria(15.50, "Entretenimiento")  # Llama a la función para eliminar un gasto por monto y categoría
#listar_gastos()  # Llama a la función para listar los gastos registrados después de eliminar uno

def filtrar_gastos_por_categoria(categoria):
    """
    Filtra los gastos registrados por categoría.

    Args:
        categoria (str): Categoría por la cual filtrar los gastos.

    Returns:
        list: Lista de gastos filtrados por categoría.
    """
    gastos_filtrados = [gasto for gasto in gastos if gasto['categoria'] == categoria]
    return gastos_filtrados
    #dudas: 1) ¿porque la variable gasto se repite antes y despues del for ?
'''La variable gasto se repite antes y después del for porque se está
    utilizando una comprensión de listas y la sintaxis de la comprensión
    de listas requiere que se defina una variable para
        representar cada elemento de la lista.  '''
#2) que es comprension de listas: 
''' La comprensión de listas es una forma concisa y legible
    de crear listas en Python. Permite generar una nueva lista
    aplicando una expresión a cada elemento de una secuencia o iterable,
        opcionalmente filtrando elementos según una condición. La sintaxis
        básica es: [expresión for elemento in iterable if condición].'''



print(filtrar_gastos_por_categoria("Hogar"))  # Llama a la función para filtrar los gastos por categoría





registro_gasto_input=input("¿Deseas registrar un nuevo gasto? (s/n): ").lower()

registro_gasto_input = registro_gasto_input.strip()  # Elimina espacios en blanco al inicio y al final

if registro_gasto_input == 's':
    categoria = input("Ingrese la categoría del gasto: ")
    monto = float(input("Ingrese el monto del gasto: "))
    registrar_gasto(gastos, categoria, monto)
    print(f"Gasto registrado: {categoria} - ${monto: .2f}")

else:
    print("No se registró ningún gasto.")



















#duda

''''como se puede guardar la lista de gastos en un archivo JSON 
para que los datos persistan entre ejecuciones del programa?
Para guardar la lista de gastos en un archivo JSON y asegurar que los datos
 persistan entre ejecuciones del programa, puedes utilizar el módulo `json` de Python.
   Aquí tienes un ejemplo de cómo hacerlo: 
   paso 1: Guardar la lista de gastos en un archivo JSON
   paso 2: Cargar la lista de gastos desde un archivo JSON
   paso 3: Integrar la funcionalidad de guardar y cargar en tu programa'''


def guardar_gastos_en_json(gastos, nombre_archivo):
    """
    Guarda la lista de gastos en un archivo JSON.

    Args:
        gastos (list): Lista de gastos a guardar.
        nombre_archivo (str): Nombre del archivo JSON donde se guardarán los gastos.

    Returns:
        None
    """
    with open(nombre_archivo, 'w') as archivo:
        json.dump(gastos, archivo, indent=4) # json. dump es una función que se utiliza para convertir un objeto python a uno JSON y escribirlo en un archivo.json. en este caso funciona con 3 parametros: 1) gastos: es la lista de gastos que se desea guardar en el archivo JSON. 2) archivo: es el objeto de archivo abierto en modo escritura ('w') donde se escribirá el contenido JSON. 3) indent=4: es un parámetro opcional que especifica la cantidad de espacios para la sangría en el archivo JSON resultante, lo que hace que sea más legible para los humanos.

    '''dudas: 
    1) que significa indent=4 en json.dump?:
    El parámetro `indent=4` en `json.dump` se utiliza para formatear el archivo JSON de 
    salida con una sangría de 4 espacios, lo que hace que el archivo sea más legible 
    para los humanos. Cada nivel de anidación en la estructura de datos se indenta
      con 4 espacios, facilitando la visualización de la jerarquía de los datos.
   
    
    2) que significa 'w' en open(nombre_archivo, 'w')?:
    El modo `'w'` en la función `open` significa "write" (escribir). Cuando abres
      un archivo en modo `'w'`, si el archivo ya existe, se sobrescribirá y se borrará su 
      contenido anterior. Si el archivo no existe, se creará uno nuevo. Este modo se utiliza 
      para escribir datos en un archivo.
    
    3) que significa json.dump(gastos, archivo)?:
    La función `json.dump(gastos, archivo)` se utiliza para serializar (convertir) la lista de gastos en 
    formato JSON y escribirla directamente en el archivo especificado.
      - `gastos`: Es la lista de gastos que deseas guardar en el archivo JSON.
    
    4) que significa with open(nombre_archivo, 'w') as archivo?:
    La línea `with open(nombre_archivo, 'w') as archivo:` es una forma de abrir un archivo en Python utilizando
      un contexto de administrador de recursos.
      - `with`: Esta palabra clave se utiliza para crear un contexto en el que se abre el archivo. 
      Esto asegura que el archivo se cierre automáticamente al salir del bloque `with`, incluso
        si ocurre un error dentro del bloque.
      - `open(nombre_archivo, 'w')`: Abre el archivo con el nombre especificado en modo escritura (`'w'`).
        Si el archivo no existe, se creará uno nuevo. Si ya existe, su contenido se sobrescribirá.
      - `as archivo`: Asigna el objeto de archivo abierto a la variable `archivo`, que se puede 
      utilizar dentro del bloque `with` para realizar operaciones de lectura o escritura en el archivo.
    '''

    

guardar_gastos_en_json(gastos, 'gastos.json')  # Llama a la función para guardar los gastos en un archivo JSON

def leer_gastos_desde_json(nombre_archivo):
    """
    Lee la lista de gastos desde un archivo JSON.

    Args:
        nombre_archivo (str): Nombre del archivo JSON desde donde se leerán los gastos.

    Returns:
        list: Lista de gastos leída desde el archivo JSON.
    """
    try:
        with open(nombre_archivo, 'r') as archivo:
            gastos = json.load(archivo)# json.load se encarga de transformar el contenido del archivo JSON en un objeto de Python (en este caso, una lista de diccionarios).
            return gastos
    except FileNotFoundError:
        print(f"No se encontró el archivo: {nombre_archivo}")
        return []

print (leer_gastos_desde_json('gastos.json'))  # Llama a la función para leer los gastos desde un archivo JSON




#función para guardar los inputs de los gastos en un archivo JSON
def guardar_gastos_input_en_json(nombre_archivo):
    """
    Guarda los gastos ingresados por el usuario en un archivo JSON.

    Args:
        nombre_archivo (str): Nombre del archivo JSON donde se guardarán los gastos.

    Returns:
        None
    """
    gastos_input = []
    while True: #por que se utiliza un bucle while True: para permitir al usuario ingresar múltiples gastos hasta que decida salir. El bucle continuará solicitando la categoría y el monto del gasto hasta que el usuario ingrese 'salir' como categoría, momento en el cual se romperá el bucle con break.
        categoria = input("Ingrese la categoría del gasto (o 'salir' para terminar): ")
        if categoria.lower() == 'salir':
            break
        monto = float(input("Ingrese el monto del gasto: "))
        gasto = {
            'categoria': categoria,
            'monto': monto
        }
        gastos_input.append(gasto)



    with open(nombre_archivo, 'w') as archivo:
        json.dump(gastos_input, archivo, indent=4)

        #dudas: 1) porque cada vez que se ejecuta la función guardar_gastos_input_en_json, se sobrescribe el archivo JSON existente con los nuevos gastos ingresados por el usuario. Esto significa que los gastos anteriores se perderán y solo se guardarán los gastos ingresados en la última ejecución de la función. Si deseas mantener un historial de todos los gastos ingresados, tendrías que leer primero el archivo JSON existente, agregar los nuevos gastos a la lista y luego guardar la lista completa nuevamente en el archivo JSON.

guardar_gastos_input_en_json('gastos_input.json')  # Llama a la función para guardar los gastos ingresados por el usuario en un archivo JSONs

leer_gastos_desde_json('gastos_input.json')  # Llama a la función para leer los gastos desde un archivo JSON


