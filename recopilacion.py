estudiantes = []
nombres = set()

while True:
    print("1. Registrar estudiante")
    print("2. Ver estudiantes")
    print("3. Salir")

    opcion = input("Elige una opcion: ")

    if opcion == "1":
        nombre = input("Nombre: ")

        if nombre in nombres:
            print("Ese nombre ya esta registrado, no me lo repita")
            continue

        edad = int(input("Edad: "))
        altura = float(input("Altura en metros: "))
        es_estudiante = input("Es estudiante? (si/no): ").lower() == "si"
        nota = float(input("Nota (0 a 100): "))

        if nota < 0 or nota > 100:
            print("Esa nota esta mala, ponga una de verdad")
            continue

        faltas = int(input("Faltas: "))
        proyecto = input("Entrego proyecto? (True/False): ") == "True"

        if nota >= 90:
            clasificacion = "Excelente"
        elif nota >= 80:
            clasificacion = "Muy bueno"
        elif nota >= 70:
            clasificacion = "Bueno"
        elif nota >= 60:
            clasificacion = "Regular"
        else:
            clasificacion = "Reprobado"

        aprobo = nota >= 70 and faltas <= 3 and proyecto

        if faltas > 5:
            aprobo = False

        resultado = "Paso con toda" if aprobo else "Nooo papi, no paso"

        resumen = (nombre, nota, faltas)

        estudiante = {
            "nombre": nombre,
            "edad": edad,
            "altura": altura,
            "estudiante": es_estudiante,
            "nota": nota,
            "faltas": faltas,
            "proyecto": proyecto,
            "clasificacion": clasificacion,
            "resultado": resultado,
            "resumen": resumen
        }

        estudiantes.append(estudiante)
        nombres.add(nombre),

        print("Listo, estudiante guardado")

        if nota == 100 and faltas == 0:
            print("Epa, reconocimiento por excelencia, ¡que teso!")

    elif opcion == "2":
        if len(estudiantes) == 0:
            print("No hay nadie todavia, la lista esta vacia")
        else:
            print("Aqui estan los que van:")
            for e in estudiantes:
                print("Nombre:", e["nombre"])
                print("Edad:", e["edad"])
                print("Altura:", format(e["altura"], ".2f"))
                print("Nota:", e["nota"])
                print("Clasificacion:", e["clasificacion"])
                print("Resultado:", e["resultado"])
                print("-" * 20)

    elif opcion == "3":
        print("Bueno, nos vemos, programa terminado")
        break

    else:
        print("Esa opcion no existe, elija bien")