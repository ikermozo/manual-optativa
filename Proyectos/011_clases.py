# Definición de una clase (CamelCase)
class MyEmptyPerson:
    pass

print(MyEmptyPerson)
print(MyEmptyPerson())

# Clase con constructor (__init__) y atributos
class Person:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname

my_person = Person("Iker", "Mozo")
print(f"{my_person.name} {my_person.surname}")

# Clase con métodos y lógica interna
class Person:
    def __init__(self, name, surname):
        self.full_name = f"{name} {surname}"

    def walk(self):
        print(f"{self.full_name} está caminando")

my_person = Person("Iker", "Mozo")
print(my_person.full_name)
my_person.walk()

# Modificar propiedades de un objeto ya creado
my_person.full_name = "Pedro Benito"
print(my_person.full_name)