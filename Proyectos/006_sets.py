my_set = set()
my_other_set = {}

print(type(my_set))
print(type(my_other_set))

my_other_set = {"Geral", "Lopez", 35} #crear el conjunto
print(type(my_other_set))

print(len(my_other_set))

my_other_set.add("Geral")
print(my_other_set)
my_other_set = {"Geral", "Lopez", 35, "Geral"}
print(type(my_other_set))
my_other_set.add("Geral")
print(my_other_set)  #No mantienen una posición fija, no se puede acceder por indice

print("Geral" in my_other_set)
print("Lopezs" in my_other_set)

my_other_set = {"Python", "Geral", "Developer"}

my_other_set.remove("Geral")
print(my_other_set)

my_other_set.clear()#eliminar por completo
print(my_other_set)

my_other_set = {"Python", "Geral", "Developer"}

#del my_other_set
#print(my_other_set)

my_set = {"Geraldin", "Sanchez", 35}
my_list = list(my_set)
print(my_list)
print(my_list[0])

my_other_set = {"java", "php", "Python"}

my_new_set = my_set.union(my_other_set)
print(my_new_set)
