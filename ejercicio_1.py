especialistas_senior = 0
residentes_junior = 0

while True:
    try:
        medicos = int(input("Ingrese el número de médicos que quiere registrar: "))
        if medicos > 0:
            break
        else:
            print("¡Registro médico inválido! Ingresa un entero positivo para continuar.")
    except:
        print("¡Registro médico inválido! Ingresa un entero positivo para continuar.")

for i in range(medicos):
    while True:
        nombre = input(f"Ingrese el nombre del médico (minimo 6 caracteres, sin espacios) {i + 1}: ").strip()
        if len(nombre) < 6 or ' ' in nombre:
            print("Error: El nombre debe tener al menos 6 caracteres y no contener espacios.")
        else:
            print(f"Registro exitoso: Médico {nombre} registrado.")
            break
    while True:
        try:
            experiencia = int(input(f"Ingrese los años de experiencia del médico {nombre}: "))
            if experiencia < 0:
                print("¡Error clínico! Ingresa un número entero positivo para la experiencia.")
            elif experiencia >= 5:
                print(f"El médico {nombre} es un especialista senior.")
                especialistas_senior += 1
                break
            else:
                residentes_junior += 1
                print(f"El médico {nombre} es un residente junior.")
                break
        except:
            print("¡Error clínico! Ingresa un número entero positivo para la experiencia")
print(f"¡El hospital cuenta con {especialistas_senior} especialistas senior y {residentes_junior} residentes junior! ¡Sistema listo para operar!.")



