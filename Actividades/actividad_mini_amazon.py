CATALOGO = {
	"A001": {"nombre": "Teclado Mecánico", "precio": 49.99, "stock": 10, "peso_kg": 0.9},
	"A002": {"nombre": "Ratón Gaming", "precio": 25.50, "stock": 5, "peso_kg": 0.2},
	"A003": {"nombre": "Monitor 24\"", "precio": 149.00, "stock": 3, "peso_kg": 3.5},
	"A004": {"nombre": "Auriculares", "precio": 35.99, "stock": 0, "peso_kg": 0.4},
	"A005": {"nombre": "Webcam HD", "precio": 39.90, "stock": 7, "peso_kg": 0.3},
}

CODIGOS_PROMO = {
	"ENVIOFREE": {"tipo": "envio", "descuento": 1.0},
	"DESC10": {"tipo": "total", "descuento": 0.10},
}

# Muestra todos los productos del catálogo
def mostrar_catalogo(catalogo):
    for codigo, datos in catalogo.items():
        print(f"Código: {codigo} | Producto: {datos['nombre']} | Precio: {datos['precio']}€ | Stock: {datos['stock']} unidades | Peso: {datos['peso_kg']} kg")

# Valida si un código existe en el catálogo usando for-else
def validar_codigo_producto(catalogo, codigo):
    for cod in catalogo:
        if cod == codigo:
            return True
    else:
        return False

# Añade productos al carrito verificando stock
def agregar_al_carrito(carrito, catalogo, codigo, cantidad):
    if codigo in catalogo:
        if catalogo[codigo]["stock"] >= cantidad:
            if codigo in carrito:
                carrito[codigo] += cantidad
            else:
                carrito[codigo] = cantidad
            print(f"Añadido {cantidad} x {catalogo[codigo]['nombre']} al carrito")
        else:
            print("Stock insuficiente")
    else:
        print("Código no válido")

# Calcula subtotal, IVA y peso total del carrito
def calcular_totales(carrito, catalogo, iva=0.21):
    subtotal = 0
    peso_total = 0
    
    for codigo, cantidad in carrito.items():
        subtotal += catalogo[codigo]["precio"] * cantidad
        peso_total += catalogo[codigo]["peso_kg"] * cantidad
    
    total_iva = subtotal * (1 + iva)
    
    return {
        "subtotal": subtotal,
        "iva": subtotal * iva,
        "total_con_iva": total_iva,
        "peso_total": peso_total
    }

# Calcula el coste de envío según peso y zona
def calcular_envio(peso_total, zona="PENINSULA"):
    if zona == "PENINSULA":
        if peso_total <= 1:
            return 5.00
        elif peso_total <= 5:
            return 10.00
        else:
            return 20.00
    elif zona == "BALEARES":
        if peso_total <= 1:
            return 7.00
        elif peso_total <= 5:
            return 12.00
        else:
            return 25.00
    elif zona == "CANARIAS":
        if peso_total <= 1:
            return 8.00
        elif peso_total <= 5:
            return 15.00
        else:
            return 30.00
    else:
        return 0.00

# Aplica códigos promocionales al total y envío
def aplicar_promos(total, envio, *codigos):
    total_descuento = 0
    envio_final = envio
    
    for codigo in codigos:
        if codigo in CODIGOS_PROMO:
            promo = CODIGOS_PROMO[codigo]
            if promo["tipo"] == "envio":
                envio_final = envio * (1 - promo["descuento"])
            elif promo["tipo"] == "total":
                total_descuento += total * promo["descuento"]
    
    return {
        "total_final": total - total_descuento + envio_final,
        "descuento_aplicado": total_descuento,
        "envio_final": envio_final
    }

def main():
    # Inicialización de variables
    carrito = {}
    pedidos_confirmados = []
    pedidos_cancelados = []
    ventas_por_producto = {}
    
    # Bucle principal del menú
    while True:
        print("\n1. Ver catálogo")
        print("2. Añadir al carrito")
        print("3. Quitar producto del carrito")
        print("4. Ver carrito")
        print("5. Confirmar pedido")
        print("0. Salir")
        
        opcion = input("Elige una opción: ")
        
        # Mostrar catálogo
        if opcion == "1":
            mostrar_catalogo(CATALOGO)
        # Añadir producto al carrito
        elif opcion == "2":
            codigo = input("Introduce el código del producto: ").upper()
            if validar_codigo_producto(CATALOGO, codigo):
                cantidad = int(input("Introduce la cantidad: "))
                agregar_al_carrito(carrito, CATALOGO, codigo, cantidad)
            else:
                print("Código no válido")
        # Quitar producto del carrito
        elif opcion == "3":
            codigo = input("Introduce el código del producto a quitar: ").upper()
            if codigo in carrito:
                del carrito[codigo]
                print("Producto eliminado del carrito")
            else:
                print("El producto no está en el carrito")
        # Ver carrito
        elif opcion == "4":
            if carrito:
                print("\nCARRITO:")
                for codigo, cantidad in carrito.items():
                    print(f"{CATALOGO[codigo]['nombre']} x{cantidad} - {CATALOGO[codigo]['precio']}€ c/u")
            else:
                print("El carrito está vacío")
        # Confirmar pedido
        elif opcion == "5":
            if carrito:
                # Calcular totales
                totales = calcular_totales(carrito, CATALOGO)
                zona = input("Introduce la zona de envío (PENINSULA/BALEARES/CANARIAS): ").upper()
                envio = calcular_envio(totales["peso_total"], zona)
                
                # Mostrar resumen
                print("\nRESUMEN DEL PEDIDO:")
                print(f"Subtotal: {totales['subtotal']:.2f}€")
                print(f"IVA: {totales['iva']:.2f}€")
                print(f"Total con IVA: {totales['total_con_iva']:.2f}€")
                print(f"Envío: {envio:.2f}€")
                
                # Aplicar promociones
                codigos_promo = input("Introduce códigos promocionales separados por comas (o Enter para omitir): ").upper().split(",")
                codigos_promo = [c.strip() for c in codigos_promo if c.strip()]
                
                resultado = aplicar_promos(totales["total_con_iva"], envio, *codigos_promo)
                print(f"Total final: {resultado['total_final']:.2f}€")
                
                # Confirmar o cancelar pedido
                confirmacion = input("Confirmar pedido (S/N): ").upper()
                if confirmacion == "S":
                    # Descontar stock y registrar ventas
                    for codigo, cantidad in carrito.items():
                        CATALOGO[codigo]["stock"] -= cantidad
                        if codigo in ventas_por_producto:
                            ventas_por_producto[codigo] += cantidad
                        else:
                            ventas_por_producto[codigo] = cantidad
                    pedidos_confirmados.append(carrito.copy())
                    print("Pedido confirmado")
                    carrito = {}
                else:
                    pedidos_cancelados.append(carrito.copy())
                    print("Pedido cancelado")
                    carrito = {}
            else:
                print("El carrito está vacío")
        # Salir y mostrar informe final
        elif opcion == "0":
            print("\nINFORME FINAL:")
            print(f"Pedidos confirmados: {len(pedidos_confirmados)}")
            print(f"Pedidos cancelados: {len(pedidos_cancelados)}")
            
            # Mostrar ventas usando for-else
            for producto in ventas_por_producto:
                print(f"{CATALOGO[producto]['nombre']}: {ventas_por_producto[producto]} unidades vendidas")
            else:
                if not ventas_por_producto:
                    print("No hubo ventas")
            
            # Mostrar producto más vendido
            if ventas_por_producto:
                producto_mas_vendido = max(ventas_por_producto, key=ventas_por_producto.get)
                print(f"Producto más vendido: {CATALOGO[producto_mas_vendido]['nombre']} con {ventas_por_producto[producto_mas_vendido]} unidades")
            
            break
        else:
            print("Opción no válida")
    else:
        # Mensaje de while-else
        print("Programa finalizado sin salir correctamente")

main()