'''el numero de amnstrong es todo numero que la suma de los digitos de cada numero elevado a 
la cifra del numero tiene el mismo valor que el numero inicial.
    ejemplo: 153
    1 al cubo + 5 al cubo + 3 al cubo = 1+125+27 = 153'''

'''escribe una funcion que verifique si un numero es o no de amnstrong'''

def es_numero_armstrong(n):
    # Convertir el número a cadena para poder iterar sobre sus dígitos
    str_n = str(n)
    # Calcular la cantidad de dígitos
    num_digitos = len(str_n)
    # Calcular la suma de los dígitos elevados a la potencia del número de dígitos
    suma = sum(int(digito) ** num_digitos for digito in str_n) 
    # Comparar la suma con el número original
    return suma == n

print(es_numero_armstrong(153))  # True
print(es_numero_armstrong(9474))  # True
print(es_numero_armstrong(123))  # False




'''la conjetura de collatz dicta que si agarras cualquier numero siempre vas a poder llegar a 1  bajo
cierto constructo:
si el numero es par lo divides entre 2 
 y si es impar lo muliplicas por 3 le sumas 1

hacer un programa que devuelva el numero de escalones que se tuvo que operar para llegar a 1'''

def conjetura_collatz(num):
    # Verificar que el número sea un entero positivo
    if not isinstance(num, int) or num <= 0:
        raise ValueError("Solo se permiten enteros positivos")
    
    pasos = 0
    while num > 1:
        if num % 2 == 0: # si es par
            num //= 2 # dividir entre 2
        else:
            num = num * 3 + 1
        pasos += 1 # contar el paso
    return pasos
print(conjetura_collatz(100))  # Devuelve el número de pasos para llegar a 1



'''creando funcion que nos devuelva true si el año es biciesto o false si no lo es'''
def es_bisiesto(año):
    '''recordemos que para que un año sea
    bisiesto se deben tomar en cuenta varias 
    condiciones: 
        debe ser divisible entre 4 y no debe ser divisible entre 100
        o debe ser divisible entre 400'''
    return ((año % 4 == 0) and (año % 100 != 0)) or (año % 400 == 0) 
print(es_bisiesto(2100))  # False
print(es_bisiesto(2000))  # True






'''calcular cual de 2 pizzas conviene mejor comprar dependiendo del radio'''


def comparar_pizzas(radio1, precio1, radio2, precio2):
    # Calcular el área de cada pizza
    area1 = 3.14159 * radio1**2
    area2 = 3.14159 * radio2**2

    # Calcular el costo por unidad de área para cada pizza
    costo_por_area1 = precio1 / area1
    costo_por_area2 = precio2 / area2

    # Devolver la pizza que tenga el menor costo por unidad de área
    if costo_por_area1 < costo_por_area2:
        return 1
    else:
        return 2

# Ejemplo de uso
print(comparar_pizzas(10, 15, 15, 25))  # Devuelve 1 si la primera pizza es la mejor opción


'''función de ver si una pizza es mejor que otra dependiendo del area de cada una''' 
def cual_pizza_Es_mejor(piza_pequeña, piza_grande):
    area_A= 3.14159 * piza_pequeña**2
    area_B= 3.14159 * piza_grande**2

    if area_A *2  > area_B:
        return "la pizza pequeña es mejor"
    else:
        return "la pizza grande es mejor"

print(cual_pizza_Es_mejor(10, 15))  # Devuelve cuál pizza es mejor








