
my_condition = 0
#incorrecto:
# while my_condition < 10:
#   print(my_condition) bucle infinito

while my_condition < 10:
    print(my_condition)
    my_condition+=2

else:
    print("Mi condición es mayor o igual que 10")

print("La ejecución continúa")


while my_condition < 10:
    print(my_condition)
    my_condition += 2
if my_condition == 10:
    print("Mi condición es igual que 10")
else:
    print("Mi condición es mayor o igual que 10")

print("La ejecución continúa")

while my_condition < 20:
    my_condition += 1

    if my_condition == 15:
        print("Mi condición es 15")

    print(my_condition)

print("La ejecución continúa")

while my_condition < 20:
    my_condition += 1

    if my_condition == 15:
        print("Se detiene la ejecución")
        break

    print(my_condition)

print("La ejecución continúa")

#Bucle FOR

my_list = [35, 24, 63, 53, 30, 30, 17]

for element in my_list:
    print(element)

my_set = {"iker", "mozo", 19}

for element in my_set:
    print(element)

my_tuple = (19, 2.00, "iker", "mozo", "gamero")

for element in my_tuple:
    print(element)

#los dict solo me imprime las claves no los valores.

my_dict = {"Nombre": "iker", "Apellido": "mozo", "Edad": 19, 1: "Python"}

for element in my_dict:
    print(element)

for element in my_dict.values():
    print(element)
else:
    print("El bule for para diccionario ha finalizado")

for element in my_dict.items():
    print(element)
else:
    print("El bule for para diccionario ha finalizado")


for element in my_dict:
    print(element)

    if element == "Edad":
        continue
else:
    print("El bucle for para diccionario ha finalizado")


