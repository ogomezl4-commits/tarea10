# Tarea10 Oscar Gómez - Listas enlazadas
# Incluye lo solicitado por el ingeniero Miguel Pichiya: lista simple, ordenada, pila, cola, doblemente enlazada y circular

class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None
        self.anterior = None


# ================= LISTA SIMPLE =================
class ListaSimple:
    def __init__(self):
        self.cabeza = None

    def insertar(self, dato):
        nuevo = Nodo(dato)
        if self.cabeza is None:
            self.cabeza = nuevo
        else:
            actual = self.cabeza
            while actual.siguiente:
                actual = actual.siguiente
            actual.siguiente = nuevo

    def eliminar(self, dato):
        actual = self.cabeza
        anterior = None

        while actual:
            if actual.dato == dato:
                if anterior is None:
                    self.cabeza = actual.siguiente
                else:
                    anterior.siguiente = actual.siguiente
                print("Dato eliminado.")
                return
            anterior = actual
            actual = actual.siguiente

        print("Dato no encontrado.")

    def buscar(self, dato):
        actual = self.cabeza
        while actual:
            if actual.dato == dato:
                print("Dato encontrado.")
                return
            actual = actual.siguiente
        print("Dato no encontrado.")

    def mostrar(self):
        actual = self.cabeza
        if actual is None:
            print("La lista está vacía.")
            return

        while actual:
            print(actual.dato, end=" -> ")
            actual = actual.siguiente
        print("None")


# ================= LISTA ORDENADA =================
class ListaOrdenada:
    def __init__(self):
        self.cabeza = None

    def insertar(self, dato):
        nuevo = Nodo(dato)

        if self.cabeza is None or dato < self.cabeza.dato:
            nuevo.siguiente = self.cabeza
            self.cabeza = nuevo
        else:
            actual = self.cabeza
            while actual.siguiente and actual.siguiente.dato < dato:
                actual = actual.siguiente
            nuevo.siguiente = actual.siguiente
            actual.siguiente = nuevo

    def mostrar(self):
        actual = self.cabeza
        if actual is None:
            print("La lista está vacía.")
            return

        while actual:
            print(actual.dato, end=" -> ")
            actual = actual.siguiente
        print("None")


# ================= PILA =================
class Pila:
    def __init__(self):
        self.tope = None

    def push(self, dato):
        nuevo = Nodo(dato)
        nuevo.siguiente = self.tope
        self.tope = nuevo

    def pop(self):
        if self.tope is None:
            print("La pila está vacía.")
        else:
            print("Elemento eliminado:", self.tope.dato)
            self.tope = self.tope.siguiente

    def mostrar(self):
        actual = self.tope
        if actual is None:
            print("La pila está vacía.")
            return

        while actual:
            print(actual.dato)
            actual = actual.siguiente


# ================= COLA =================
class Cola:
    def __init__(self):
        self.frente = None
        self.final = None

    def enqueue(self, dato):
        nuevo = Nodo(dato)

        if self.frente is None:
            self.frente = nuevo
            self.final = nuevo
        else:
            self.final.siguiente = nuevo
            self.final = nuevo

    def dequeue(self):
        if self.frente is None:
            print("La cola está vacía.")
        else:
            print("Elemento eliminado:", self.frente.dato)
            self.frente = self.frente.siguiente

            if self.frente is None:
                self.final = None

    def mostrar(self):
        actual = self.frente
        if actual is None:
            print("La cola está vacía.")
            return

        while actual:
            print(actual.dato, end=" <- ")
            actual = actual.siguiente
        print("Final")


# ================= LISTA DOBLEMENTE ENLAZADA =================
class ListaDoble:
    def __init__(self):
        self.cabeza = None

    def insertar(self, dato):
        nuevo = Nodo(dato)

        if self.cabeza is None:
            self.cabeza = nuevo
        else:
            actual = self.cabeza
            while actual.siguiente:
                actual = actual.siguiente
            actual.siguiente = nuevo
            nuevo.anterior = actual

    def mostrar_adelante(self):
        actual = self.cabeza
        if actual is None:
            print("La lista está vacía.")
            return

        while actual:
            print(actual.dato, end=" <-> ")
            actual = actual.siguiente
        print("None")

    def mostrar_atras(self):
        actual = self.cabeza
        if actual is None:
            print("La lista está vacía.")
            return

        while actual.siguiente:
            actual = actual.siguiente

        while actual:
            print(actual.dato, end=" <-> ")
            actual = actual.anterior
        print("None")


# ================= LISTA CIRCULAR =================
class ListaCircular:
    def __init__(self):
        self.cabeza = None

    def insertar(self, dato):
        nuevo = Nodo(dato)

        if self.cabeza is None:
            self.cabeza = nuevo
            nuevo.siguiente = self.cabeza
        else:
            actual = self.cabeza
            while actual.siguiente != self.cabeza:
                actual = actual.siguiente
            actual.siguiente = nuevo
            nuevo.siguiente = self.cabeza

    def mostrar(self):
        if self.cabeza is None:
            print("La lista está vacía.")
            return

        actual = self.cabeza
        while True:
            print(actual.dato, end=" -> ")
            actual = actual.siguiente
            if actual == self.cabeza:
                break
        print("(vuelve al inicio)")


# ================= MENÚ PRINCIPAL =================
def menu():
    lista_simple = ListaSimple()
    lista_ordenada = ListaOrdenada()
    pila = Pila()
    cola = Cola()
    lista_doble = ListaDoble()
    lista_circular = ListaCircular()

    while True:
        print("\n===== MENÚ PRINCIPAL =====")
        print("1. Lista simple")
        print("2. Lista ordenada")
        print("3. Pila")
        print("4. Cola")
        print("5. Lista doblemente enlazada")
        print("6. Lista circular")
        print("7. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            dato = int(input("Ingrese un dato: "))
            lista_simple.insertar(dato)
            lista_simple.mostrar()

        elif opcion == "2":
            dato = int(input("Ingrese un dato: "))
            lista_ordenada.insertar(dato)
            lista_ordenada.mostrar()

        elif opcion == "3":
            print("1. Push")
            print("2. Pop")
            sub = input("Seleccione: ")

            if sub == "1":
                dato = int(input("Ingrese un dato: "))
                pila.push(dato)
            elif sub == "2":
                pila.pop()

            pila.mostrar()

        elif opcion == "4":
            print("1. Enqueue")
            print("2. Dequeue")
            sub = input("Seleccione: ")

            if sub == "1":
                dato = int(input("Ingrese un dato: "))
                cola.enqueue(dato)
            elif sub == "2":
                cola.dequeue()

            cola.mostrar()

        elif opcion == "5":
            dato = int(input("Ingrese un dato: "))
            lista_doble.insertar(dato)
            print("Lista hacia adelante:")
            lista_doble.mostrar_adelante()
            print("Lista hacia atrás:")
            lista_doble.mostrar_atras()

        elif opcion == "6":
            dato = int(input("Ingrese un dato: "))
            lista_circular.insertar(dato)
            lista_circular.mostrar()

        elif opcion == "7":
            print("Programa finalizado.")
            break

        else:
            print("Opción inválida.")


menu()