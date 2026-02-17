
#capitalize(), upper(), count(), isnumeric(), lower(), isupper(), startswith()

lenguaje = "coliflor"

print("La palabra: ", lenguaje)

print("La palabra con la primera letra en mayúscula ", lenguaje.capitalize() )

print(" La palabra completamente en mayúsculas: ", lenguaje.upper())

print(" Cuántas veces aparece la letra 'c' en la palabra: ", lenguaje.count("c"))

print("Si la palabra está formada únicamente por números: ", lenguaje.isnumeric())

print(" Una comprobación numérica usando el texto '1': ", "1".isnumeric())

print("La palabra en minúsculas: ", lenguaje.lower() )

print("Si la palabra está completamente en mayúsculas: ", lenguaje.isupper() )

print("Si la palabra comienza con 'py': ", lenguaje.startswith("py"))
