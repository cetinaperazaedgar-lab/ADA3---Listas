# ============================================
# PROGRAMA PRINCIPAL: POSTRES E INGREDIENTES
# ============================================

# Estructura principal
postres = {
    "Pastel": ["harina", "azúcar", "huevo", "mantequilla"],
    "Flan": ["huevo", "leche", "azúcar"],
    "Gelatina": ["agua", "gelatina", "azúcar"]
}

# ============================================
# SUBPROGRAMAS
# ============================================

def mostrar_ingredientes(postres, nombre_postre):
    """a. Imprime los ingredientes de un postre"""
    if nombre_postre in postres:
        print(f"\nIngredientes del postre '{nombre_postre}':")
        for ing in postres[nombre_postre]:
            print(f"- {ing}")
    else:
        print(f"\nEl postre '{nombre_postre}' no existe.")


def insertar_ingrediente(postres, nombre_postre, nuevo_ing):
    """b. Inserta un nuevo ingrediente"""
    if nombre_postre in postres:
        if nuevo_ing not in postres[nombre_postre]:
            postres[nombre_postre].append(nuevo_ing)
            print(f"\nIngrediente '{nuevo_ing}' añadido al postre '{nombre_postre}'.")
        else:
            print(f"\nEl ingrediente '{nuevo_ing}' ya existe en '{nombre_postre}'.")
    else:
        print(f"\nEl postre '{nombre_postre}' no existe.")


def eliminar_ingrediente(postres, nombre_postre, ing):
    """c. Elimina un ingrediente"""
    if nombre_postre in postres:
        if ing in postres[nombre_postre]:
            postres[nombre_postre].remove(ing)
            print(f"\nIngrediente '{ing}' eliminado del postre '{nombre_postre}'.")
        else:
            print(f"\nEl ingrediente '{ing}' no se encontró en '{nombre_postre}'.")
    else:
        print(f"\nEl postre '{nombre_postre}' no existe.")


def alta_postre(postres, nombre_postre, ingredientes):
    """d. Da de alta un nuevo postre"""
    if nombre_postre not in postres:
        postres[nombre_postre] = ingredientes
        print(f"\nPostre '{nombre_postre}' agregado con éxito.")
    else:
        print(f"\nEl postre '{nombre_postre}' ya existe.")


def baja_postre(postres, nombre_postre):
    """e. Da de baja un postre con todos sus ingredientes"""
    if nombre_postre in postres:
        del postres[nombre_postre]
        print(f"\nPostre '{nombre_postre}' eliminado.")
    else:
        print(f"\nEl postre '{nombre_postre}' no existe.")


# ============================================
# SUBPROGRAMA: ELIMINAR REPETIDOS
# ============================================

def eliminar_repetidos(postres):
    """
    Elimina postres duplicados y también ingredientes repetidos
    dentro de cada lista.
    """
    print("\n--- Eliminando duplicados ---")

    # Eliminar ingredientes duplicados dentro de cada postre
    for postre, ingredientes in postres.items():
        ingredientes_unicos = list(dict.fromkeys(ingredientes))  # mantiene el orden
        postres[postre] = ingredientes_unicos

    # Eliminar postres duplicados (con mismo nombre, no debería ocurrir en un diccionario)
    nombres_unicos = list(dict.fromkeys(postres.keys()))
    postres_final = {nombre: postres[nombre] for nombre in nombres_unicos}

    print("Duplicados eliminados correctamente.")
    return postres_final


# ============================================
# MENÚ PRINCIPAL
# ============================================

def menu():
    while True:
        print("\n=== MENÚ DE POSTRES ===")
        print("1. Mostrar ingredientes de un postre")
        print("2. Insertar ingrediente")
        print("3. Eliminar ingrediente")
        print("4. Dar de alta un postre")
        print("5. Dar de baja un postre")
        print("6. Eliminar duplicados")
        print("7. Mostrar todos los postres")
        print("0. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Ingrese el nombre del postre: ")
            mostrar_ingredientes(postres, nombre)

        elif opcion == "2":
            nombre = input("Ingrese el nombre del postre: ")
            ing = input("Ingrese el nuevo ingrediente: ")
            insertar_ingrediente(postres, nombre, ing)

        elif opcion == "3":
            nombre = input("Ingrese el nombre del postre: ")
            ing = input("Ingrese el ingrediente a eliminar: ")
            eliminar_ingrediente(postres, nombre, ing)

        elif opcion == "4":
            nombre = input("Ingrese el nombre del nuevo postre: ")
            ingredientes = input("Ingrese los ingredientes separados por coma: ").split(",")
            ingredientes = [i.strip() for i in ingredientes]
            alta_postre(postres, nombre, ingredientes)

        elif opcion == "5":
            nombre = input("Ingrese el nombre del postre a eliminar: ")
            baja_postre(postres, nombre)

        elif opcion == "6":
            global postres
            postres = eliminar_repetidos(postres)

        elif opcion == "7":
            print("\n--- Lista completa de postres ---")
            for p, ing in postres.items():
                print(f"{p}: {ing}")

        elif opcion == "0":
            print("Saliendo del programa...")
            break

        else:
            print("Opción inválida. Intente de nuevo.")


# ============================================
# EJECUCIÓN
# ============================================
menu()