import script as ndm

def mostrar_menu():
    print("\n--- Menú de gestión de dispositivos ---")
    print("1. Agregar dispositivo")
    print("2. Listar dispositivos")
    print("3. Actualizar dispositivo")
    print("4. Eliminar dispositivo")
    print("5. Salir")

def agregar():
    nombre = input("Ingresa el nombre del dispositivo: ")
    tipo = input("Ingresa el tipo de dispositivo: ")
    res = ndm.agregar_dispositivo(nombre, tipo)
    print("Resultado:", res)

def listar():
    dispositivos = ndm.listar_dispositivos()
    if dispositivos:
        print("\nDispositivos actuales:")
        for d in dispositivos:
            print(d)
    else:
        print("No hay dispositivos registrados.")

def actualizar():
    try:
        device_id = int(input("Ingresa el ID del dispositivo a actualizar: "))
    except ValueError:
        print("ID inválido.")
        return
    nombre = input("Nuevo nombre: ")
    tipo = input("Nuevo tipo: ")
    res = ndm.actualizar_dispositivo(device_id, nombre, tipo)
    print("Resultado:", res)

def eliminar():
    try:
        device_id = int(input("Ingresa el ID del dispositivo a eliminar: "))
    except ValueError:
        print("ID inválido.")
        return
    res = ndm.eliminar_dispositivo(device_id)
    print("Resultado:", res)

def main():
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ").strip()
        if opcion == "1":
            agregar()
        elif opcion == "2":
            listar()
        elif opcion == "3":
            actualizar()
        elif opcion == "4":
            eliminar()
        elif opcion == "5":
            print("Saliendo...")
            break
        else:
            print("Opción inválida, intenta de nuevo.")

if __name__ == "__main__":
    main()
