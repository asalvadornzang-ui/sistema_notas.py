print("=== SISTEMA DE LISTA DE NOTAS PARA ESTUDIANTES ===")

aprobados = []
recuperacion = []
reprobados = []

while True:
    print("\nAprobados:", len(aprobados))
    print("Recuperación:", len(recuperacion))
    print("Reprobados:", len(reprobados))

    nombre = input("Nombre de estudiante (o 'Salir'): ")
    
    if nombre == "Salir":
        break

    edad = int(input(f"{nombre}, ingresa tu edad: "))
    curso = input(f"{nombre}, ingresa tu curso: ")

    nota1 = int(input("Nota 1: "))
    nota2 = int(input("Nota 2: "))
    nota3 = int(input("Nota 3: "))

    media = (nota1 + nota2 + nota3) / 3

    if media >= 6:
        print(f"{nombre}, pasaste al siguiente curso. ¡Felicidades!")
        aprobados.append(nombre)

    elif media == 5:
        print(f"{nombre}, harás examen de recuperación")
        recuperacion.append(nombre)

    else:
        print(f"{nombre}, estás reprobado")
        reprobados.append(nombre)

# Mostrar resultados finales
print("\n=== RESULTADOS FINALES ===")
print("Aprobados:", aprobados)
print("Recuperación:", recuperacion)
print("Reprobados:", reprobados)
    

