from nodo import Nodo
import networkx as nx
import matplotlib.pyplot as plt


OPERADORES_BINARIOS = {"|", "."}
OPERADORES_UNARIOS = {"*", "+", "?"}


def construir_arbol(postfix):
    pila = []

    for caracter in postfix:

        if caracter in OPERADORES_BINARIOS:
            if len(pila) < 2:
                raise ValueError(
                    f"No hay suficientes operandos para '{caracter}'"
                )

            derecho = pila.pop()
            izquierdo = pila.pop()

            nuevo_nodo = Nodo(
                caracter,
                izquierdo,
                derecho
            )

            pila.append(nuevo_nodo)

        elif caracter in OPERADORES_UNARIOS:
            if len(pila) < 1:
                raise ValueError(
                    f"No hay suficientes operandos para '{caracter}'"
                )

            hijo = pila.pop()

            nuevo_nodo = Nodo(
                caracter,
                hijo
            )

            pila.append(nuevo_nodo)

        else:
            pila.append(Nodo(caracter))

    if len(pila) != 1:
        raise ValueError(
            "La expresion postfix no genero un arbol valido"
        )

    return pila.pop()


def copiar_arbol(nodo):
    if nodo is None:
        return None

    return Nodo(
        nodo.valor,
        copiar_arbol(nodo.izquierdo),
        copiar_arbol(nodo.derecho)
    )


def simplificar_arbol(nodo):
    if nodo is None:
        return None

    nodo.izquierdo = simplificar_arbol(nodo.izquierdo)
    nodo.derecho = simplificar_arbol(nodo.derecho)

    # R+ = R.R*
    if nodo.valor == "+":
        expresion = nodo.izquierdo
        copia = copiar_arbol(expresion)

        estrella = Nodo(
            "*",
            copia
        )

        return Nodo(
            ".",
            expresion,
            estrella
        )

    # R? = (R|ε)
    if nodo.valor == "?":
        expresion = nodo.izquierdo
        epsilon = Nodo("ε")

        return Nodo(
            "|",
            expresion,
            epsilon
        )

    return nodo


def agregar_nodos_grafo(
    grafo,
    nodo,
    posiciones,
    x=0,
    y=0,
    separacion=1.0
):
    if nodo is None:
        return

    identificador = id(nodo)

    grafo.add_node(
        identificador,
        etiqueta=nodo.valor
    )

    posiciones[identificador] = (x, y)

    if nodo.izquierdo is not None:
        id_izquierdo = id(nodo.izquierdo)

        grafo.add_edge(
            identificador,
            id_izquierdo
        )

        agregar_nodos_grafo(
            grafo,
            nodo.izquierdo,
            posiciones,
            x - separacion,
            y - 1,
            separacion / 2
        )

    if nodo.derecho is not None:
        id_derecho = id(nodo.derecho)

        grafo.add_edge(
            identificador,
            id_derecho
        )

        agregar_nodos_grafo(
            grafo,
            nodo.derecho,
            posiciones,
            x + separacion,
            y - 1,
            separacion / 2
        )


def dibujar_arbol(raiz, titulo, nombre_archivo):
    grafo = nx.DiGraph()
    posiciones = {}

    agregar_nodos_grafo(
        grafo,
        raiz,
        posiciones
    )

    etiquetas = nx.get_node_attributes(
        grafo,
        "etiqueta"
    )

    plt.figure(figsize=(14, 8))

    nx.draw(
        grafo,
        posiciones,
        labels=etiquetas,
        with_labels=True,
        node_size=1800,
        font_size=12,
        font_weight="bold",
        arrows=False
    )

    plt.title(titulo)

    plt.savefig(
        nombre_archivo,
        dpi=150,
        bbox_inches="tight"
    )

    plt.close()