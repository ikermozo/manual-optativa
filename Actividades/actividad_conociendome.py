#Datos personales
print("DATOS PERSONALES:")
nombre_completo = (input("Introduce tu nombre completo:"))
edad = int(input("Introduce tu edad:"))
estudiante = bool(input("Eres estudiante?"))

print("Tipo nombre:", type(nombre_completo))
print("Tipo edad", type(edad))
print("Tipo estudiante", type(estudiante))

new_edad = str(edad)
print("Tipo de nueva edad: ", type(new_edad))
print("")

#Gustos personales
print("GUSTOS PERSONALES:")
leer = input("Que te gusta leer?")
música = input("Que música escuchas?")
viajar = input("A donde te gustaria viajar?")

gustos = [leer, música, viajar]
print(gustos)
print(len(gustos))

gustos_modificados = gustos * 2

print(gustos_modificados)
print("")
#En esta nueva lista podemos ver la anterior duplicada * 2, siguiendo el mismo patrón

#Comidas Favoritas
print("COMIDAS FAVORITAS:")
comidas_favoritas = ("pizza", "hamburguesas", "pasta")
print(comidas_favoritas)
#comidas_favoritas[2] = "jamón" sale error porqué las tuplas no son mutables, no se pueden modificar
print(len(comidas_favoritas))
print("")

#Conjunto de números
print("CONJUNTO DE NÚMEROS:")
numeros = {1, 2, 2, 3, 4, 5, 6}
print(numeros)#no se repiten numeros
numeros.add(8)
print(numeros)
print("")
#Los conjuntos no permiten mostrar contenido que esté repetido

#Tipos de datos y resumen
print("TIPOS DE DATOS Y RESUMEN:")
print(type(nombre_completo))
print(type(gustos))
print(type(comidas_favoritas))
print(type(numeros))

resumen = [gustos, comidas_favoritas, numeros]
print(resumen)
print("")
#Podemos ver como comnina dentro de una nueva lista los diferentes tipos de datos conservando su sintaxi, [], (), {}

#Reto de lógica
print("RETO DE LÓGICA:")
if(edad < 18):
    print("Eres menor de edad")
elif(edad >= 18 and edad <= 30):
    print("Eres muy joven")
else:
    print("Eres adulto")

#El código comprueba la edad del usuario, si es menor de edad, si es joven y si es un adulto





