class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None

raiz = Nodo(1)

raiz.izquierda = Nodo(2)
raiz.derecha = Nodo(3)

raiz.izquierda.izquierda = Nodo(4)
raiz.izquierda.derecha = Nodo(5)

raiz.derecha.izquierda = Nodo(6)
raiz.derecha.derecha = Nodo(7)

def imprimir_arbol(nodo, nivel=0, prefijo="Raíz: "):
    if nodo is not None:
        print("    " * nivel + prefijo + str(nodo.valor))
        imprimir_arbol(nodo.izquierda, nivel +1, "Izquierda: ")
        imprimir_arbol(nodo.derecha, nivel +1, "Derecha: ")

imprimir_arbol(raiz)


class Arbol:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None

raiz = Arbol(1)
raiz.izquierda = Arbol(2)
raiz.derecha = Arbol(3)
raiz.izquierda.izquierda = Arbol(4)
raiz.izquierda.derecha = Arbol(5)
raiz.izquierda.izquierda.izquierda = Arbol(7)
raiz.izquierda.izquierda.derecha = Arbol(8)
raiz.izquierda.derecha.derecha = Arbol(9)
raiz.derecha.derecha = Arbol(6)
raiz.derecha.derecha.derecha = Arbol(10)
raiz.derecha.derecha.derecha.izquierda = Arbol(11)
raiz.derecha.derecha.derecha.derecha = Arbol(12)

def imprimir_arbolito(arbol, nivel=0, prefijo="Raíz: "):
    if arbol is not None:
        print("    " * nivel + prefijo +str(arbol.valor))
        imprimir_arbolito(arbol.izquierda, nivel +1, "Izquierda: ")
        imprimir_arbolito(arbol.derecha, nivel +1, "Derecha: ")

imprimir_arbolito(raiz)