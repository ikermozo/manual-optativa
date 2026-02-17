def my_function():
    print("Esto es una función")

my_function()

def sum_two_values(first_number, second_number):
    print(first_number + second_number)

sum_two_values(3,8)
sum_two_values(391133, 24342)
sum_two_values(1.4, 1.8)

def sum_two_values(first_number: int, second_number: int):
    print(first_number + second_number)

sum_two_values(6,9)
sum_two_values(3748347, 2304)
sum_two_values(3.4, 6.8)

def sum_two_values_with_return(first_value, second_value):
    return first_value + second_value

sum_two_values_with_return(10, 3)

my_result = sum_two_values_with_return(10, 8)
print(my_result)

def print_name(name, surname):
    print(f"{name}{surname}")

print_name("Iker", "Mozo")

print_name(surname = "Iker", name = "Mozo")

def print_name_with_default(name, surname, alias="Sin alias"):
    print(f"{name} {surname} {alias}")

print_name_with_default("Iker", "Mozo")

print_name_with_default("Iker", "Mozo", "ZZZ")

def print_upper_texts(*texts):
    for text in texts:
        print(text.upper())

print_upper_texts("Hola", "Python", "AIDOWJIDIPJ")
print_upper_texts("Hola")

