from collections import deque

class Arbol:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None

def construir_arbol():
    raiz = Arbol(int(input("Valor para la raíz: ")))
    cola = deque()
    actual = raiz

    while actual is not None:
        opcion = input(
            f"\nNodo actual [{actual.valor}] - ¿Agregar (i)zquierdo, "
            f"(d)erecho, (s)iguiente nodo o (t)erminar?: "
        ).strip().lower()

        if opcion == "i":
            if actual.izquierda is None:
                valor = int(input("  -> Valor para el hijo izquierdo: "))
                actual.izquierda = Arbol(valor)
                cola.append(actual.izquierda)
            else:
                print("  Ya existe un hijo izquierdo.")

        elif opcion == "d":
            if actual.derecha is None:
                valor = int(input("  -> Valor para el hijo derecho: "))
                actual.derecha = Arbol(valor)
                cola.append(actual.derecha)
            else:
                print("  Ya existe un hijo derecho.")

        elif opcion == "s":
            if cola:
                actual = cola.popleft()
            else:
                print("  No hay más nodos en la cola.")
                break

        elif opcion == "t":
            break

        else:
            print("  Opción no válida.")

    return raiz

def imprimir_arbolito(arbol, nivel=0, prefijo="Raíz: "):
    if arbol is not None:
        print("    " * nivel + prefijo + str(arbol.valor))
        imprimir_arbolito(arbol.izquierda, nivel + 1, "Izquierda: ")
        imprimir_arbolito(arbol.derecha, nivel + 1, "Derecha: ")

raiz = construir_arbol()
print("\nÁrbol resultante:")
imprimir_arbolito(raiz)