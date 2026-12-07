ESPACIOS = "    "
APERTURA = {"python": ":", "java": "{"}


# Nivel de sangria de cada linea a partir de su posicion x
def niveles(lineas, lenguaje):
    if len(lineas) == 0:
        return []
    tolerancia = _tolerancia(lineas)
    bloques = [lineas[0].x]
    resultado = [0]
    for k in range(1, len(lineas)):
        x = lineas[k].x
        anterior = lineas[k - 1].texto.strip()
        texto = lineas[k].texto.strip()
        cerro = False
        if x > bloques[-1] + tolerancia or anterior.endswith(APERTURA[lenguaje]):
            bloques.append(x)
        else:
            while len(bloques) > 1 and x < bloques[-1] - tolerancia:
                bloques.pop()
                cerro = True
        llave = lenguaje == "java" and texto.startswith("}")
        if llave and not cerro and len(bloques) > 1:
            bloques.pop()
        resultado.append(len(bloques) - 1)
    return resultado


# Texto con la sangria reconstruida
def indentar(lineas, lenguaje):
    textos = []
    for linea, nivel in zip(lineas, niveles(lineas, lenguaje)):
        textos.append(ESPACIOS * nivel + linea.texto.strip())
    return "\n".join(textos)


# Distancia en x por debajo de la cual dos lineas estan en el mismo bloque
def _tolerancia(lineas):
    saltos = []
    for k in range(1, len(lineas)):
        salto = lineas[k].y - lineas[k - 1].y
        if salto > 0:
            saltos.append(salto)
    if len(saltos) == 0:
        return 20
    saltos.sort()
    return saltos[len(saltos) // 2] * 0.5