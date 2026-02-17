my_tuple = tuple()
my_other_tuple = ()

#creacion de tupla

my_tuple = (19, 1.75 , "Iker", "Mozo")

print(my_tuple)
print(type(my_tuple))

print(my_tuple[0])#primer elemento

print(my_tuple[-1])#ultimo elemento

#print(my_tuple[4]) error, fuera del rango

#my_tuple = [19, 1.75 , "Iker", "Mozo"]   (Se convertiria en una lista, por usar [])
#print(type(my_tuple))


print(my_tuple.count("Iker"))

print(my_tuple.index("Iker"))
print(my_tuple.index("Mozo"))


#my_tuple[1] = 1.30
#print(my_tuple) ERROR las tuplas son inmutables

my_sum_tuple = my_tuple + my_other_tuple
print(my_sum_tuple)

my_tuple = list(my_tuple)
print(type(my_tuple))

my_tuple[2] = "Ilerna"
my_tuple.insert(1, "Azul")
print(my_tuple)

my_tuple = tuple(my_tuple)
print(my_tuple)
print(type(my_tuple))

#del my_tuple[2]
del my_tuple
#print(my_tuple)