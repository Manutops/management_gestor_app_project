
gastos = []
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

    

    print(f"Gasto registrado: {categoria} - ${monto: .3f}")
    #dudas:
    '''- que significa " :.2f " en el print: :2f significa que el número se formateará como
      un número de punto flotante con 2 decimales. Por ejemplo, si monto es 50.75, se imprimirá
        como $50.75. Si monto fuera 50, se imprimiría como $50.00. 
'''
    print(f"Gastos actuales: {gastos}")
    

print(registrar_gasto(gastos, "Alimentos", 50.75))

print(registrar_gasto(gastos, "Transporte", 20.00))

print(registrar_gasto(gastos, "Entretenimiento", 15.50))

print(gastos)  # Muestra la lista completa de gastos registrados

