# =====================================================================
# PROGRAMA: SISTEMA DE COBRO CON DESCUENTO AUTOMÁTICO
# =====================================================================

def calcular_total_compra():
    print("--- Inicio del proceso de facturación ---")
    
    try:
        # 1. Sentencias de asignación con expresiones de entrada
        precio_articulo = float(input("Introduce el precio del artículo: "))
        cantidad = int(input("Introduce la cantidad de artículos: "))
        
        # 2. Expresión matemática que calcula un valor intermedio
        subtotal = precio_articulo * cantidad
        
        # 3. Sentencia condicional (if-elif-else) que controla el flujo
        # Usa operadores ternarios (expresiones) para calcular el descuento al vuelo
        if subtotal <= 0:
            raise ValueError("El total debe ser mayor a cero.")
            
        elif subtotal > 100:
            # Operador ternario (Expresión): evalúa y devuelve un valor directamente
            descuento = subtotal * 0.10 if cantidad >= 5 else subtotal * 0.05
            print(f"¡Se aplicó un descuento de: ${descuento}!")
            subtotal -= descuento
            
        else:
            # Cláusula 'else' de la sentencia condicional
            print("No aplica descuento para esta compra.")

        # 4. Sentencia de coincidencia de patrones (match-case)
        # Ideal para ver cláusulas 'case' en acción
        tipo_cliente = input("¿El cliente es VIP, REGULAR o NUEVO?: ").upper()
        
        match tipo_cliente:
            case "VIP":
                # Cláusula case 1
                subtotal *= 0.90
                print("Descuento adicional del 10% por ser cliente VIP.")
            case "REGULAR":
                # Cláusula case 2
                print("Cliente regular. Sin descuentos adicionales.")
            case _:
                # Cláusula case por defecto (equivalente al default de otros lenguajes)
                print("Cliente nuevo. ¡Bienvenido a la tienda!")

        print(f"El total final a pagar es: ${subtotal:.2f}")

    except ValueError as error:
        # Cláusula 'except' para manejar errores de datos o valores incorrectos
        print(f"Error de datos: {error}. Por favor, introduce números válidos.")
        
    except ZeroDivisionError:
        # Cláusula 'except' secundaria
        print("Error crítico: División por cero detectada.")
        
    else:
        # Cláusula 'else' del bloque try: solo se ejecuta si TODO salió bien
        print("Factura generada con éxito.")
        
    finally:
        # Cláusula 'finally': se ejecuta SIEMPRE para cerrar el proceso
        print("--- Proceso de facturación finalizado ---")

# Sentencia de ejecución de la función
calcular_total_compra()
