my_dict = dict()
print(type(my_dict))

my_other_dict = {
    "Nombre": "Iker",
    "Apellido": "Mozo", 
    "Edad": 19, 
    1: "Python"
} 

print(my_other_dict)

my_dict = {
    "Nombre": "Iker",
    "Apellido": "Mozo", 
    "Edad": 19, 
    "Lenguajes": {"Python", "Swift", "Kotlin"},
    "1" : "algun vpython"
}

print(my_dict)

print("Longitud de my_other_dict:", len(my_other_dict))

print("Longitud de my_dict:",len(my_dict))

print(my_dict["Nombre"])

my_dict["Nombre"] = "Pedro"

print(my_dict["Nombre"])

my_dict["Calle"] = "Calle nou"

print(my_dict)

del my_dict["Calle"]

#del my_dict  (borra todo el diccionario)

print("geral" in my_dict)#false

print("Nombre" in my_dict)#true

print(my_dict.items()) #Pares de clave-valor
print(my_dict.keys())  #Solo claves del diccionario
print(my_dict.values())  #Solo los valores del diccionario

my_new_dict = my_other_dict.fromkeys(("Nombre", 1)) #Nuevo dict con esas claves y valor none

print(my_new_dict)

my_new_dict = dict.fromkeys(my_dict)

print(my_new_dict)

my_new_dict = dict.fromkeys(my_dict, "geraldin")

print(my_new_dict)

