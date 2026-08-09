# Prioridad de los operadores
PRECEDENCIA = {
    "|": 1,
    ".": 2,
    "*": 3,
    "+": 3,
    "?": 3
}


def es_simbolo(caracter):
    """
    Retorna True si el caracter representa un simbolo
    de la expresion regular.
    """
    return caracter not in {"|", ".", "*", "+", "?", "(", ")"}


def necesita_concatenacion(anterior, actual):
    """
    Determina si entre dos caracteres debe existir
    una concatenacion explicita.
    """

    izquierda = (
        es_simbolo(anterior)
        or anterior in {"*", "+", "?", ")"}
    )

    derecha = (
        es_simbolo(actual)
        or actual == "("
    )

    return izquierda and derecha


def agregar_concatenacion(expresion):
    """
    Agrega el operador '.' donde exista una
    concatenacion implicita.

    Ejemplo:
        abb -> a.b.b
        a(b|c) -> a.(b|c)
    """

    if not expresion:
        return expresion

    resultado = expresion[0]

    for i in range(1, len(expresion)):
        anterior = expresion[i - 1]
        actual = expresion[i]

        if necesita_concatenacion(anterior, actual):
            resultado += "."

        resultado += actual

    return resultado


def infix_a_postfix(expresion):
    """
    Convierte una expresion regular de notacion
    infix a postfix utilizando Shunting Yard.
    """

    expresion = agregar_concatenacion(expresion)

    salida = []
    pila = []

    for caracter in expresion:

        # Si es un simbolo, pasa directamente a la salida
        if es_simbolo(caracter):
            salida.append(caracter)

        # Parentesis izquierdo
        elif caracter == "(":
            pila.append(caracter)

        # Parentesis derecho
        elif caracter == ")":

            while pila and pila[-1] != "(":
                salida.append(pila.pop())

            if not pila:
                raise ValueError("Parentesis desbalanceados")

            pila.pop()

        # Operadores postfix
        elif caracter in {"*", "+", "?"}:
            salida.append(caracter)

        # Operadores binarios
        elif caracter in {"|", "."}:

            while (
                pila
                and pila[-1] != "("
                and PRECEDENCIA[pila[-1]] >= PRECEDENCIA[caracter]
            ):
                salida.append(pila.pop())

            pila.append(caracter)

    # Vaciar los operadores restantes
    while pila:

        operador = pila.pop()

        if operador in {"(", ")"}:
            raise ValueError("Parentesis desbalanceados")

        salida.append(operador)

    return "".join(salida)