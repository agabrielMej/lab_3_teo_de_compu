# Laboratorio 3 - Árbol Sintáctico de Expresiones Regulares

Programa desarrollado en Python para convertir expresiones regulares de notación infix a postfix utilizando el algoritmo **Shunting Yard** y posteriormente construir su árbol sintáctico.

El programa lee las expresiones regulares desde un archivo de texto, realiza la conversión a postfix, construye el árbol sintáctico y genera una imagen del árbol correspondiente.

## Requisitos

- Python 3
- NetworkX
- Matplotlib

Las librerías necesarias se encuentran en el archivo `requirements.txt`.

Para instalarlas ejecutar:

```bash
py -m pip install -r requirements.txt
```

## Estructura del proyecto

```text
lab3/
│
├── arboles/
│   ├── arbol_1.png
│   ├── arbol_2.png
│   ├── arbol_3.png
│   └── arbol_4.png
│
├── src/
│   ├── arboles.py
│   ├── convertir.py
│   ├── main.py
│   └── nodo.py
│
├── expresiones.txt
├── requirements.txt
└── README.md
```

## Ejecución

Desde la carpeta principal del proyecto ejecutar:

```bash
py src/main.py
```

El programa leerá automáticamente las expresiones almacenadas en:

```text
expresiones.txt
```

## Expresiones utilizadas

```text
(a*|b*)+
((ε|a)|b*)*
(a|b)*abb(a|b)*
0?(1?)?0*
```

## Funcionamiento

El programa realiza los siguientes pasos:

1. Lee las expresiones regulares desde `expresiones.txt`.
2. Agrega explícitamente el operador de concatenación `.`.
3. Convierte cada expresión de infix a postfix utilizando el algoritmo Shunting Yard.
4. Construye el árbol sintáctico utilizando objetos de la clase `Nodo`.
5. Simplifica los operadores `+` y `?`.
6. Genera gráficamente cada árbol utilizando NetworkX y Matplotlib.
7. Guarda los árboles generados como imágenes dentro de la carpeta `arboles`.

Las simplificaciones utilizadas son:

```text
R+ = R.R*
R? = (R|ε)
```

## Resultados

Después de ejecutar el programa se generan:

```text
arboles/arbol_1.png
arboles/arbol_2.png
arboles/arbol_3.png
arboles/arbol_4.png
```

Cada imagen corresponde al árbol sintáctico de una de las expresiones almacenadas en `expresiones.txt`.

## Video de demostración

Video de ejecución del programa:

**YouTube:** https://www.youtube.com/watch?v=61OP6aktSF0