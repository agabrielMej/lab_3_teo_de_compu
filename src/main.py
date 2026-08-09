import os

from convertir import agregar_concatenacion, infix_a_postfix
from arboles import construir_arbol, simplificar_arbol, dibujar_arbol


def leer_expresiones(archivo):
    expresiones = []

    with open(archivo, "r", encoding="utf-8") as archivo_texto:
        for linea in archivo_texto:
            expresion = linea.strip()

            if expresion:
                expresiones.append(expresion)

    return expresiones


def main():
    expresiones = leer_expresiones("expresiones.txt")

    carpeta_arboles = "arboles"

    os.makedirs(
        carpeta_arboles,
        exist_ok=True
    )

    print("CONVERSION DE EXPRESIONES REGULARES")
    print("=" * 50)

    for i, expresion in enumerate(expresiones, start=1):

        expresion_con_concatenacion = agregar_concatenacion(expresion)
        postfix = infix_a_postfix(expresion)

        print(f"\nExpresion {i}")
        print(f"Original: {expresion}")
        print(f"Concatenacion explicita: {expresion_con_concatenacion}")
        print(f"Postfix: {postfix}")

        raiz = construir_arbol(postfix)
        raiz = simplificar_arbol(raiz)

        nombre_archivo = os.path.join(
            carpeta_arboles,
            f"arbol_{i}.png"
        )

        dibujar_arbol(
            raiz,
            f"Expresion {i}: {expresion}",
            nombre_archivo
        )

        print(f"Arbol guardado en: {nombre_archivo}")

    print("\n" + "=" * 50)
    print("Proceso terminado.")
    print("Todos los arboles fueron generados correctamente.")


if __name__ == "__main__":
    main()