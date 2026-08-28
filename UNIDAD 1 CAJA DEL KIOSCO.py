
# Ejercicio 1: Caja del Kiosco

# 1. Pedir nombre del cliente (solo letras, validar con .isalpha() en while, no vacío)
nombre = input("Cliente: ")
while not nombre.isalpha() or nombre == "":
    print("Error: Ingrese un nombre válido (solo letras y no vacío).")
    nombre = input("Cliente: ")

# 2. Pedir cantidad de productos (número entero positivo > 0)
cant_input = input("Cantidad de productos: ")
while not cant_input.isdigit() or int(cant_input) <= 0:
    print("Error: Ingrese un número entero mayor a 0.")
    cant_input = input("Cantidad de productos: ")

cant_productos = int(cant_input)

total_sin_descuentos = 0.0
total_con_descuentos = 0.0

# 3. Por cada producto (usar for)
for i in range(1, cant_productos + 1):
    # Pedir precio (entero, validar .isdigit())
    precio_input = input(f"Producto {i} - Precio: ")
    while not precio_input.isdigit():
        print("Error: El precio debe ser un número entero.")
        precio_input = input(f"Producto {i} - Precio: ")
    
    precio = int(precio_input)
    
    # Pedir si tiene descuento S/N (validar con while)
    desc_input = input("Descuento (S/N): ").lower()
    while desc_input not in ["s", "n"]:
        print("Error: Ingrese 's' o 'n'.")
        desc_input = input("Descuento (S/N): ").lower()
    
    total_sin_descuentos += precio
    
    if desc_input == "s":
        # Aplicar 10% de descuento
        precio_final = precio * 0.90
    else:
        precio_final = precio
        
    total_con_descuentos += precio_final

ahorro_total = total_sin_descuentos - total_con_descuentos
promedio = total_con_descuentos / cant_productos

# 4. Mostrar resultados finales
print(f"Total sin descuentos: ${total_sin_descuentos}")
print(f"Total con descuentos: ${total_con_descuentos:.2f}")
print(f"Ahorro: ${ahorro_total:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")