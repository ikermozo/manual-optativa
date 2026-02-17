my_condition = True

if my_condition:
    print("Se ejecuta la condicion del if")

print("La ejecución continúa")

my_condition = 5 * 2 #10

if my_condition == 11:
    print("Se ejecuta la condición del primer if")

if my_condition == 10:
    print("Se ejecuta la condición del segundo if")

if my_condition > 10:
    print("Es mayor que 10")
else:
    print("Es menor o igual que 10")

print("La ejecución continúa")

if my_condition > 10 and my_condition < 20:
    print("Es mayor que 10 y menor que 20")
else:
    print("Es menor o igual que 10 o mayor o igual que 20")

print("La ejecución continúa")

if my_condition > 10 and my_condition < 20:
    print("Es mayor que 10 y menor que 20")
elif my_condition == 1:
    print("Es igual a 1")
else:
    print("Es menor o igual que 10 o mayor o igual que 20")

print("La ejecución continúa")

my_string = ""
if my_string == "": 
    print("Mi cadena de texto es vacía")

my_string = "Mi cadena de texto"
if not my_string:
    print("Mi cadena de texto es vacía")