my_string = "Mi String"
my_other_string = "Mi otro String"

print(len(my_string))
print(len(my_other_string))

print(my_string + my_other_string)

print(my_string + " " +my_other_string)

my_new_line_string = "Este es un String\ncon salto de línea"

print(my_new_line_string)

my_tab_string = "\tEste es un String con tabulación"

print(my_tab_string)

my_scape_string = "\\t Este es un String \\n escapado"

print(my_scape_string)

#formateo
name, surname, age = "Iker", "Mozo", 19
print("Mi nombre es " + name + " " + surname + " y mi edad es " + str(age))

print("Mi nombre es %s %s y mi edad es %d" %(name, surname, age))

print("Mi nombre es {} {} y mi edad es {}".format(name, surname, age))

#forma actual
print(f"Mi nombre es {name} {surname} y mi edad es {age}")

#Desempaquetador de caracteres
lenguaje = "Python"

a,b,c,d,e,f = lenguaje

print(a)
print(b)
print(c)
print(d)
print(e)
print(f)

lenguaje_slice = lenguaje[1:3]# el índice 3 no se incluye
print(lenguaje_slice)

lenguaje_slice = lenguaje[1:]# del 1 al final(el 0 no)
print(lenguaje_slice)

lenguaje_slice = lenguaje[-2:]# los dos ultimos carácteres
print(lenguaje_slice)

#reverse
reversed_lenguaje = lenguaje[::-1]

print(reversed_lenguaje)

#funciones

print("Primera letra en mayúsculas: ", lenguaje.capitalize())
print("Todo en mayúsculas: ", lenguaje.upper())
print("Cuenta las veces que aparece 't':", lenguaje.count("t"))
print("Verifica que todos los caracteres sean numeros: ", lenguaje.isnumeric())
print("1 es un numero? ", "1".isnumeric())
print("Todo en minúsculas: ", lenguaje.lower())
print("Comprueba si está en mayúsculas: ", lenguaje.upper().isupper())
print("Compruena si comienza con py: ", lenguaje.startswith("py"))


