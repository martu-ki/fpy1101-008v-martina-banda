libros_disponibles = 120
prestamos = 0

print("¡Bienvenido al sistema de gestión de préstamos de la Biblioteca Central!")

while True:
    print("===MENÚ PRINCIPAL===")
    print("1. Libros disponibles")
    print("2. Realizar préstamo")
    print("3. Devolver préstamo")
    print("4. Historial de préstamos")
    print("5. Salir")

    opcion = input("Seleccione una opción (1-5): ")
    if opcion == '1':
        print(f"Libros disponibles: {libros_disponibles}")
    elif opcion == '2':
        while True:
            try:
                cantidad_prestar = int(input("Ingrese la cantidad de libros a prestar: "))
                if cantidad_prestar <= 0:
                    print("Cantidad inválida. Por favor, ingrese un número entero positivo.")
                elif cantidad_prestar > libros_disponibles:
                    print(f"No hay suficientes libros disponibles. Solo quedan {libros_disponibles} libros.")
                else:
                    libros_disponibles -= cantidad_prestar
                    prestamos += cantidad_prestar
                    print("Préstamo realizado con éxito.")
                    break
            except:
                print("Entrada inválida. Por favor, ingrese un número entero positivo.")
    elif opcion == '3':
        while True:
            try:
                cantidad_devolver = int(input("Ingrese la cantidad de libros a devolver: "))
                if cantidad_devolver <= 0:
                    print("Cantidad inválida. Por favor, ingrese un número entero positivo.")
                elif libros_disponibles + cantidad_devolver > 120:
                    print(f"No se pueden devolver tantos libros. La capacidad máxima es de 120 libros.")
                else:
                    libros_disponibles += cantidad_devolver
                    prestamos -= cantidad_devolver
                    print("Devolución realizada con éxito.")
                    break
            except:
                print("Entrada inválida. Por favor, ingrese un número entero positivo.")
    elif opcion == '4':
        print(f"Historial de préstamos: {prestamos} libros prestados.")
        
    elif opcion == '5':
        print("Gracias por utilizar nuestro software, hasta la próxima.")
        break
    else:
        print("Opción inválida. Por favor, seleccione una opción del 1 al 5.")