print(" SISTEMA DE RUTAS Y TARIFAS ")

print("1. Ibagué - El Salado ($2500)")
print("2. Ibagué - Picaleña ($2800)")
print("3. Ibagué - Mirolindo ($3000)")
print("4. Ibagué - Boquerón ($3200)")
print("5. Ibagué - San Juan ($3500)")

opcion = int(input("elija una ruta (1-5): "))

match opcion:
    case 1:
        ruta = "Ibagué - El Salado"
        precio = 2500
    case 2:
        ruta = "Ibagué - Picaleña"
        precio = 2800
    case 3:
        ruta = "Ibagué - Mirolindo"
        precio = 3000
    case 4:
        ruta = "Ibagué - Boquerón"
        precio = 3200
    case 5:
        ruta = "Ibagué - San Juan"
        precio = 3500
    case _:
        print("Opción inválida.")
        exit()

pasajeros = int(input("Ingrese cantidad de pasajeros (máx 30): "))

if pasajeros > 30:
    print(" Error: una buseta solo puede llevar 30 pasajeros")
elif pasajeros <= 0:
    print(" Error: número inválido de pasajeros")
else:
    total = pasajeros * precio
    print("RESULTADO")
    print("Ruta:", ruta)
    print("Pasajeros:", pasajeros)
    print("Precio por pasaje:", precio)
    print("Total recaudado:",total)