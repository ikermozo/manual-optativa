#Dos formas de crear una lista
my_list = list()
my_other_list = []

print(len(my_list))

my_list = [34, 56, 47, 83, 23, 23, 43]#Lista con 7 elementos

print(my_list)

print(len(my_list))#Cuenta cuantos elementos hay en una lista

my_other_list = [33, "1.56", "Pedro", "Martinez"]

print(type(my_other_list))

print(my_other_list[0])
print(my_other_list[1])
print(my_other_list[3])

print(my_other_list[-1])
print(my_other_list[-2])

# print(my_other_list[4]) Si intentas acceder a una posición que no existe obtendrás un error

print(my_other_list.count("Pedro"))
print(my_list.count(23))

#Desempaquetado
age, height, name, surname = my_other_list

print(f"Mi edad es {age}, mi altura es {height}, mi nombre es {name}, mi apellido es {surname}")

name, height, age, surname = my_other_list[2], my_other_list[1], my_other_list[0], my_other_list[3]

#Concatenación de listas 

print(my_list + my_other_list)

my_list = "Hola python"

print(my_list)
print(type(my_list))

#Convertir a lista
my_list = [my_list]

print(my_list)
print(type(my_list))

my_other_list.append("Ilerna")#Agrega al final de la lista

print(my_other_list)

my_other_list.insert(1,"Azul")#Agrega a una posición en concreto

print(my_other_list)

my_other_list[1] = "Rojo"#Reemplaza la posicion 1(Azul), por un nuevo valor

print(my_other_list)

#remove
my_list = [34, 56, 47, 83, 23, 23, 43]

my_list.remove(23)#Con elementos duplicados solo elimina el primer valor que coincide

print(my_list)

#pop

print(my_list.pop())#Elimina el ultimo elemento

print(my_list)

print(my_list.pop(2))#Elimina el elemento de la posicion 2

print(my_list)

#clear vacia completamente una lista

my_list.clear()
print(my_list)

#duplicar la lista sin modificar la original
my_list = [34, 56, 47, 83, 23, 23, 43]

my_new_list = my_list.copy()

print(my_new_list)

#Para invertir el orden de la nueva lista
my_new_list.reverse()
print(my_new_list)

#Ordena de menor a mayor sus elementos
my_new_list.sort()
print(my_new_list)