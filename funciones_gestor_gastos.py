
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
    