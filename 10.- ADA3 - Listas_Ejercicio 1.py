class NodoIngrediente:
    def __init__(self, nombre):
        self.nombre = nombre
        self.siguiente = None


class ListaIngredientes:
    def __init__(self):
        self.cabeza = None

    def insertar(self, nombre):
        nuevo = NodoIngrediente(nombre)
        if not self.cabeza:
            self.cabeza = nuevo
        else:
            actual = self.cabeza
            while actual.siguiente:
                actual = actual.siguiente
            actual.siguiente = nuevo

    def eliminar(self, nombre):
        actual = self.cabeza
        anterior = None
        while actual:
            if actual.nombre == nombre:
                if anterior:
                    anterior.siguiente = actual.siguiente
                else:
                    self.cabeza = actual.siguiente
                print(f"Ingrediente '{nombre}' eliminado.")
                return
            anterior = actual
            actual = actual.siguiente
        print(f"Ingrediente '{nombre}' no encontrado.")

    def mostrar(self):
        actual = self.cabeza
        if not actual:
            print("  (Sin ingredientes)")
            return
        while actual:
            print(f"  - {actual.nombre}")
            actual = actual.siguiente


class Postre:
    def __init__(self, nombre):
        self.nombre = nombre
        self.ingredientes = ListaIngredientes()


class ListaPostres:
    def __init__(self):
        self.postres = []

    def agregar_postre(self, nombre, ingredientes):
        for p in self.postres:
            if p.nombre == nombre:
                print("El postre ya existe.")
                return
        nuevo = Postre(nombre)
        for ing in ingredientes:
            nuevo.ingredientes.insertar(ing)
        self.postres.append(nuevo)
        self.postres.sort(key=lambda x: x.nombre)
        print(f"Postre '{nombre}' agregado correctamente.")

    def eliminar_postre(self, nombre):
        for p in self.postres:
            if p.nombre == nombre:
                self.postres.remove(p)
                print(f"Postre '{nombre}' eliminado.")
                return
        print("No se encontró el postre.")

    def mostrar_ingredientes(self, nombre):
        for p in self.postres:
            if p.nombre == nombre:
                print(f"\nIngredientes de '{nombre}':")
                p.ingredientes.mostrar()
                return
        print("Postre no encontrado.")

    def insertar_ingrediente(self, nombre_postre, ingrediente):
        for p in self.postres:
            if p.nombre == nombre_postre:
                p.ingredientes.insertar(ingrediente)
                print(f"Ingrediente '{ingrediente}' agregado a '{nombre_postre}'.")
                return
        print("Postre no encontrado.")

    def eliminar_ingrediente(self, nombre_postre, ingrediente):
        for p in self.postres:
            if p.nombre == nombre_postre:
                p.ingredientes.eliminar(ingrediente)
                return
        print("Postre no encontrado.")

    def mostrar_todos(self):
        print("\n📋 Lista de Postres:")
        if not self.postres:
            print(" (Vacía)")
            return
        for p in self.postres:
            print(f"- {p.nombre}:")
            p.ingredientes.mostrar()

if __name__ == "__main__":
    lista = ListaPostres()
    print(60*"=")
    print("🍰 Gestión de Postres 🍰")
    lista.agregar_postre("Pastel de Chocolate", ["Harina", "Azúcar", "Cacao", "Huevos"])
    lista.agregar_postre("Flan", ["Leche", "Huevo", "Azúcar"])
    lista.agregar_postre("Helado", ["Leche", "Crema", "Vainilla"])

    lista.mostrar_ingredientes("Pastel de Chocolate")

    lista.insertar_ingrediente("Flan", "Caramelo")

    lista.eliminar_ingrediente("Pastel de Chocolate", "Azúcar")

    lista.eliminar_postre("Helado")

    lista.mostrar_todos()
    print(60*"=")