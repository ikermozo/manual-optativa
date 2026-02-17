#Andrés Ponce, Iker Mozo
#LIBER ()
#Libreria
nombre_empresa = "liber"
año_fundacion = 2000
ingresos_mensuales = 4000
es_internacional = True
lista_productos = []
ganancias_mensuales = [2000, 3000, 1000, 4000, 7000]

nombre_usuario = input("Introduce tu nombre:")
edad_usuario = int(input("Introduce tu edad: "))
if edad_usuario >= 18:
    print(f"Bienvenido a {nombre_empresa.upper()}, {nombre_usuario}")
else:
    print("Eres menor de edad.")
    exit()

while True :
    print("1. Introducir Libro: \n2. Descuentos: \n3. Libros Disponibles(Listar Libros): \n4. Editar Libros: \n5. Generos Literarios: \n6. Salir")
    opcion = int(input("Introduce la opción: ")) 
    if opcion == 1:
        print("------Introducir Libro-----")
        titulo = input("Introduce el título: ")
        año =  int(input("Introduce el año: "))
        autor =  input("Introduce el autor: ")
        precio =  input("Introduce el precio: ")

        productos = [titulo.capitalize(), año, autor.lower(), precio]
    
        lista_productos.append(productos)

        print(f"El numero de carácteres de tu título es:{len(titulo)}")
        print(f"El numero de veces que aparece 'a' en tu título es:{titulo.count('a')}")
        print(f"EL título es un numero: {titulo.isnumeric()}")
        print(f"Autor {autor} en mayúsculas: {autor.upper()}")
        print(f"El autor {autor} empieza por la letra 'e': {autor.startswith('e')}")
        print(f"Primeras 3 letras del título: {titulo[:3]}")
        print(f"Últimas 2 letras: {titulo[-2:]}")

    elif opcion == 2:
        productos_descuentos = ("Lolita", 2002 , "Pedrito", 45)
        descuento = int(input("Introduce cuanto descuento quieres sobre el libro Lolita:"))
        producto_final = productos_descuentos[3] * (descuento/100)
        print(f"El precio del producto finalmente sera de {productos_descuentos[3]-producto_final}, aplicando un descuento de {descuento}%")     
        print(f"¿Cuántas veces aparece 2002? {productos_descuentos.count(2002)}")
        print(f"Posición de 'Pedrito': {productos_descuentos.index('Pedrito')}")
        lista_productos_descuento = list(productos_descuentos)
        print(f"Tupla convertida a lista {lista_productos_descuento}")
    elif opcion == 3:
        print(lista_productos)   
    elif opcion == 4:
        print(lista_productos)  
        opcion2 = int(input("1. Eliminar libro por titulo: \n2. Eliminar todos los libros: \n3.Insert: \n4.Elimina el ultimo libro: \n5.Copiar: \n6.Ganancias mensuales invertidas: \n7.Ganancias mensuales ordenadas: "))
        if(opcion2 == 1):
            titulo_delete = input("Introduce el titulo del libro que quieres eliminar:")
            for producto in lista_productos:
                print(producto)
                if(producto[0] == (titulo_delete)):
                    lista_productos.remove(producto)
                    print("Has eliminado el libro exitosamente!")
                print("Lista de productos Actualizada: ", lista_productos)  
        elif opcion2 == 2:
            lista_productos.clear()
            print(f"Todos los productos han sido eliminados!!\n La lista vacia:{lista_productos}")
        elif opcion2 == 3:
            print("Introduce los datos de tu nuevo libro")
            titulo_nuevo = input("Introduce el titulo:")
            año_nuevo = input("Introduce el año:")
            autor_nuevo = input("Introduce el autor:")
            precio_nuevo = input("Introduce el precio:")
            producto_nuevo = [titulo_nuevo, año_nuevo, autor_nuevo, precio_nuevo]
            lista_productos.insert(0, producto_nuevo)
        elif opcion2 == 4:
            lista_productos.pop()
            print("El ultimo producto ha sido eliminado!")
        elif opcion2 == 5:
            lista_copy = lista_productos.copy()
            print(f"La lista original ha sido copiada!\n La original {lista_productos} y la copiada {lista_copy}")
        elif opcion2 == 6:
            ganancias_mensuales.reverse()
            print(f"La lista invertida: {ganancias_mensuales}")
        elif opcion2 == 7:
            ganancias_mensuales.sort()
            print(f"La lista ordenada: {ganancias_mensuales}")

    elif opcion == 5:
        print("-----Gestión de Géneros Literarios-----")
        generos = {"Ficción", "Poesía", "Terror"}
        print(f"Géneros actuales: {generos}")
        
        nuevo_genero = input("Agrega un género: ")
        generos.add(nuevo_genero)
        print(f"Géneros actualizados: {generos}")
        
        eliminar = input("¿Género a eliminar? ")
        if eliminar in generos:
            generos.remove(eliminar)
        
        otros_generos = {"Drama", "Ficción", "Ciencia"}
        print(f"Unión de géneros: {generos.union(otros_generos)}")
        print(f"Diferencia: {generos.difference(otros_generos)}")

    elif opcion != 1 and opcion != 2 and opcion != 3 and opcion != 4 and opcion != 5:
        if opcion == 6:
            print("Vuelve pronto!")
            break  
        else:
            print("No has introducido una opcion correcta!")
            
        
        

