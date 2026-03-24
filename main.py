# Sistema de inventario de productos
# El programa debe tener un menú con estas opciones:

# Agregar producto — pedir nombre, precio y cantidad. El nombre solo letras, el precio y cantidad deben ser números positivos.
# Ver productos — mostrar todos los productos con su nombre, precio y cantidad.
# Ver estadísticas — mostrar el producto más caro, el más barato y el valor total del inventario (precio × cantidad de cada producto sumados).
# Salir
import csv
inventario = []

def agregar_producto ():
    
    while True:
        nombre = input("Ingrese el nombre del producto: \n")
        if nombre.replace(" ", "").isalpha():
            break
        else:
            print("Solo ingrese letras, intente de nuevo.")
            
            
    while True:
        try:
            precio = float(input("Ingrese el precio: \n"))
            if precio < 0:
                print("El precio debe ser positivo, intente de nuevo.")
            else:
                break
        except:
            print("Valor invalido, ingrese nuevamente.")
            
    while True:
        try:
            cantidad = float(input("Ingrese la cantidad: \n"))
            if cantidad < 0:
                print("La cantidad debe ser positiva, intente de nuevo.")
            else:
                break
        except:
            print("Cantidad invalida, intente nuevamente.")
            
    producto = {"nombre": nombre, "precio": precio, "cantidad": cantidad}
    inventario.append(producto)
    print(f"Producto: '{nombre}' agregado correctamente!")
        
def ver_productos():
    if len(inventario) == 0:
        print("No hay ningun producto en el inventario.")
    else:
        for producto in inventario:
            print(f"Producto: {producto['nombre']} | Precio: {producto['precio']} | Cantidad: {producto['cantidad']}")
            
def ver_estadisticas():
    if len(inventario) == 0:
        print("No hay ningun producto en el inventario.")
        return
    else:
        mas_caro =max(inventario, key=lambda e: e['precio'])
        print(f"Producto mas caro: {mas_caro['nombre']}")
        
        mas_barato =min(inventario, key=lambda e: e['precio'])
        print(f"Producto mas barato: {mas_barato['nombre']}")
        
        total = 0
        
        for producto in inventario:
            total += producto['cantidad'] * producto['precio']
            
        cantidad_productos = len(inventario)
        print(f"Total de los productos: {cantidad_productos}")
        print(f"Valor total del inventario: {total}")

def guardar_csv ():
    with open ("inventario.csv", "w") as archivo:
        writer = csv.writer(archivo)
        writer.writerow(["nombre", "precio", "cantidad"])
        for producto in inventario:
            writer.writerow([producto["nombre"], producto["precio"], producto["cantidad"]])
        print("Inventario guardado correctamente!")

        
        
while True:
        print("===MENU INVENTARIO===")
        print("1. Agregar producto. ")
        print("2. Ver productos. ")
        print("3. Ver estadisticas. ")
        print("4. Guardar en CSV")
        print("5. Salir. ")
        
        opcion = input("Ingrese una opcion: \n")
        
        if opcion == "1":
            agregar_producto()
            
        elif opcion == "2":
            ver_productos()
            
        elif opcion == "3":
            ver_estadisticas()
            
        elif opcion == "4":
            guardar_csv()
                
        elif opcion == "5":
            print("Saliste, vuelve pronto!")
            break
        else:
         print("Opcion invalida, intente de nuevo.")
         

        
            