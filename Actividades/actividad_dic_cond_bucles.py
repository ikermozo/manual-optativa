alumnos = {}

#Parte 1
alumnos["ana"] = {
    "edad": 19,
    "curso": "DAW2",
    "lenguajes": {"Python", "Java"},
    "nota": 7.5
}

alumnos["iker"] = {
    "edad": 19,
    "curso": "DAW2",
    "lenguajes": {"Python", "Java"},
    "nota": 10
}

alumnos["pedro"] = {
    "edad": 23,
    "curso": "DAM2",
    "lenguajes": {"PHP", "Java"},
    "nota": 7
}

alumnos["maria"] = {
    "edad": 17,
    "curso": "DAM2",
    "lenguajes": {"Python", "C++", "Java"},
    "nota": 4.5
}

#Parte 2
for nombre, datos in alumnos.items():
    print(f"\nAlumno: {nombre.capitalize()}")
    print(f"Edad: {datos['edad']}")
    print(f"Curso: {datos['curso']}")
    print(f"Lenguajes: {(datos['lenguajes'])}")
    print(f"Nota media: {datos['nota']}")

#Parte 3
for nombre, datos in alumnos.items():
    nota = datos['nota']
    
    if nota < 5:
        calificacion = "Suspenso"
    elif nota >= 5 and nota < 7:
        calificacion = "Aprobado"
    elif nota >= 7 and nota < 9:
        calificacion = "Notable"
    else: 
        calificacion = "Sobresaliente"
    
    print(f"{nombre.capitalize()}: {nota} - {calificacion}")

#Parte 4
encontrados = False
for nombre, datos in alumnos.items():
    if datos['edad'] > 18 and datos['nota'] >= 7:
        encontrados = True
        print(f"\n {nombre.capitalize()}")
        print(f"  Edad: {datos['edad']} años")
        
        if datos['nota'] < 5:
            calificacion = "Suspenso"
        elif datos['nota'] >= 5 and datos['nota'] < 7:
            calificacion = "Aprobado"
        elif datos['nota'] >= 7 and datos['nota'] < 9:
            calificacion = "Notable"
        else: 
            calificacion = "Sobresaliente"
        
        print(f"  Nota: {datos['nota']} - {calificacion}")

if encontrados == False:
    print("No se han encontrado alumnos con esas características")

#Parte 5
while True:
    print("\n1. Mostrar todos los alumnos")
    print("2. Buscar alumno")
    print("3. Añadir alumno")
    print("4. Filtrar alumnos destacados")
    print("5. Media de notas")
    print("6. Salir")
    
    opcion = int(input("Elige un numero del 1-6: "))
    
    if opcion == 1:
        for nombre, datos in alumnos.items():
            print(f"\nAlumno: {nombre.capitalize()}")
            print(f"Edad: {datos['edad']}")
            print(f"Curso: {datos['curso']}")
            print(f"Lenguajes: {(datos['lenguajes'])}")
            print(f"Nota media: {datos['nota']}")
            
            if datos['nota'] < 5:
                calificacion = "Suspenso"
            elif datos['nota'] >= 5 and datos['nota'] < 7:
                calificacion = "Aprobado"
            elif datos['nota'] >= 7 and datos['nota'] < 9:
                calificacion = "Notable"
            else: 
                calificacion = "Sobresaliente"
            
            print(f"Calificación: {calificacion}")
    
    #Parte 6
    elif opcion == 2:
        nombre = input("Introduce el nombre del alumno que quieres buscar: ").lower().strip()
        
        if nombre in alumnos:
            datos = alumnos[nombre]
            print(f"INFORMACIÓN DE {nombre.upper()}")
            print(f"Edad: {datos['edad']} años")
            print(f"Curso: {datos['curso']}")
            print(f"Lenguajes: {(datos['lenguajes'])}")
            print(f"Nota media: {datos['nota']}")
            
            if datos['nota'] < 5:
                calificacion = "Suspenso"
            elif datos['nota'] >= 5 and datos['nota'] < 7:
                calificacion = "Aprobado"
            elif datos['nota'] >= 7 and datos['nota'] < 9:
                calificacion = "Notable"
            else: 
                calificacion = "Sobresaliente"
            
            print(f"Calificación: {calificacion}")
        else:
            print("Alumno no encontrado")
    
    #Parte 7 y 8
    elif opcion == 3:
        nombre = input("Nombre del alumno: ").lower().strip()
        
        if nombre == "salir":
            print("Operación cancelada.")
        else:
            edad = int(input("Edad: "))
            curso = input("Curso: ").strip()
            lenguajes_str = input("Lenguajes (separados por comas): ").strip()
            lenguajes = {lang.strip() for lang in lenguajes_str.split(",")}
            nota = float(input("Nota: "))
            
            alumnos[nombre] = {
                "edad": edad,
                "curso": curso,
                "lenguajes": lenguajes,
                "nota": nota
            }
            
            print(f"Alumno '{nombre}' añadido correctamente.")
    
    elif opcion == 4:
        encontrados = False
        for nombre, datos in alumnos.items():
            if datos['edad'] > 18 and datos['nota'] >= 7:
                encontrados = True
                print(f"\n {nombre.capitalize()}")
                print(f"  Edad: {datos['edad']} años")
                
                if datos['nota'] < 5:
                    calificacion = "Suspenso"
                elif datos['nota'] >= 5 and datos['nota'] < 7:
                    calificacion = "Aprobado"
                elif datos['nota'] >= 7 and datos['nota'] < 9:
                    calificacion = "Notable"
                else: 
                    calificacion = "Sobresaliente"
                
                print(f"  Nota: {datos['nota']} - {calificacion}")
        
        if encontrados == False:
            print("No se han encontrado alumnos con esas características")
    

    elif opcion == 5:
        suma = 0
        
        for datos in alumnos.values():
            suma += datos['nota']
        
        media = suma / len(alumnos)
        
        print(f"Media de notas: {media:.2f}")
    
    elif opcion == 6:
        print("Has salido del programa")
        break
    
    else:
        print("Opción inválida")