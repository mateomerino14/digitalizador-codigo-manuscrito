import re

from corrector.vocabulario import (
    FUNCIONES_COMUNES,
    OPERADORES,
    PALABRAS_RESERVADAS,
    palabras_conocidas,
)

PALABRA = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
DEFINICIONES = {"def", "class", "for", "import", "as"}
COMENTARIO = {"python": "#", "java": "//"}
ASIGNACION = re.compile(r"([A-Za-z_][A-Za-z0-9_]*)\s*=(?!=)")
SIGNOS_DE_CODIGO = "()[]{}=:;"

PLANTILLAS = {
    "python": ['if __name__ == "__main__":'],
    "java": [
        "public static void main(String[] args) {",
        "public static void main(String args[]) {",
    ],
}

PEGADAS = {
    "python": set("def for if elif while return import class in".split()),
    "java": set(
        """
        int double float char boolean long for if while return new class String
        """.split()
    ),
}


def corregir_texto(texto, lenguaje):
    conocidas = palabras_conocidas(lenguaje)
    originales = texto.split("\n")
    de_texto = lineas_de_texto(originales)
    lineas = _quitar_mayusculas(originales, lenguaje, conocidas, de_texto)
    lineas = _aplicar_plantillas(lineas, lenguaje, de_texto)
    veces = _palabras_propias(lineas, lenguaje, de_texto)
    corregidas = []
    cambios = []
    for numero, linea in enumerate(lineas, start=1):
        if numero - 1 in de_texto:
            corregidas.append(linea)
            continue
        partes = []
        for parte, es_codigo in separar_codigo(linea, lenguaje):
            if es_codigo:
                parte = _unir_operadores(parte, lenguaje)
                parte = _quitar_espacios(parte, lenguaje)
                parte = _unir_guiones(parte, conocidas, veces)
                parte = _corregir_palabras(parte, lenguaje, conocidas, veces)
                parte = _corregir_in(parte, lenguaje)
            partes.append(parte)
        corregida = "".join(partes)
        original = originales[numero - 1]
        if corregida != original:
            cambios.append({"linea": numero, "antes": original, "despues": corregida})
        corregidas.append(corregida)
    return "\n".join(corregidas), cambios


def palabra_cercana(palabra, conocidas):
    if palabra in conocidas or len(palabra) < 3:
        return None
    limite = _limite(palabra)
    mejor = None
    menor = None
    empate = False
    for conocida in conocidas:
        if len(palabra) <= 4 and palabra[0].lower() != conocida[0].lower():
            continue
        valor = distancia_letras(palabra.lower(), conocida.lower())
        if menor is None or valor < menor:
            menor = valor
            mejor = conocida
            empate = False
        elif valor == menor:
            empate = True
    if menor is None or menor > limite or empate:
        return None
    return mejor


def distancia_letras(a, b):
    filas = [list(range(len(b) + 1))]
    for i in range(1, len(a) + 1):
        filas.append([i] + [0] * len(b))
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            costo = 0 if a[i - 1] == b[j - 1] else 1
            filas[i][j] = min(
                filas[i - 1][j] + 1,
                filas[i][j - 1] + 1,
                filas[i - 1][j - 1] + costo,
            )
            intercambio = a[i - 1] == b[j - 2] and a[i - 2] == b[j - 1]
            if i > 1 and j > 1 and intercambio:
                filas[i][j] = min(filas[i][j], filas[i - 2][j - 2] + 1)
    return filas[len(a)][len(b)]


def lineas_de_texto(lineas):
    de_texto = set()
    en_docstring = False
    for k, linea in enumerate(lineas):
        comillas = linea.count('"""') + linea.count("'''")
        if en_docstring or comillas > 0 or _es_prosa(linea):
            de_texto.add(k)
        if comillas % 2 == 1:
            en_docstring = not en_docstring
    return de_texto


def _es_prosa(linea):
    for signo in SIGNOS_DE_CODIGO:
        if signo in linea:
            return False
    return len(PALABRA.findall(linea)) >= 4


def separar_codigo(linea, lenguaje):
    partes = []
    actual = ""
    comilla = None
    for k, letra in enumerate(linea):
        if comilla is None and linea.startswith(COMENTARIO[lenguaje], k):
            partes.append((actual, True))
            partes.append((linea[k:], False))
            return _sin_vacias(partes)
        if comilla is None and letra in "\"'":
            partes.append((actual, True))
            actual = letra
            comilla = letra
        elif letra == comilla:
            partes.append((actual + letra, False))
            actual = ""
            comilla = None
        else:
            actual = actual + letra
    partes.append((actual, comilla is None))
    return _sin_vacias(partes)


def _sin_vacias(partes):
    llenas = []
    for parte, es_codigo in partes:
        if parte != "":
            llenas.append((parte, es_codigo))
    return llenas


def _palabras_propias(lineas, lenguaje, de_texto):
    codigo = []
    for k, linea in enumerate(_solo_codigo(lineas, lenguaje)):
        if k not in de_texto:
            codigo.append(linea)
    repeticiones = _repeticiones(codigo)
    veces = {}
    clases = _nombres_de_clase(codigo)
    candidatas = _candidatas(codigo, repeticiones)
    candidatas.sort(key=lambda palabra: -repeticiones[palabra])
    for palabra in candidatas:
        if palabra in veces:
            continue
        una_vez = repeticiones[palabra] == 1 and palabra not in clases
        if una_vez and _propia_cercana(palabra, veces) is not None:
            continue
        veces[palabra] = repeticiones[palabra]
    return veces


def _candidatas(codigo, repeticiones):
    candidatas = []
    for linea in codigo:
        palabras = PALABRA.findall(linea)
        for k in range(len(palabras) - 1):
            if palabras[k] in DEFINICIONES:
                candidatas.append(palabras[k + 1])
        for asignada in ASIGNACION.findall(linea):
            candidatas.append(asignada)
    for palabra in repeticiones:
        if repeticiones[palabra] >= 2:
            candidatas.append(palabra)
    return candidatas


def _nombres_de_clase(codigo):
    clases = set()
    for linea in codigo:
        palabras = PALABRA.findall(linea)
        for k in range(len(palabras) - 1):
            if palabras[k] == "class":
                clases.add(palabras[k + 1])
    return clases


def _repeticiones(codigo):
    repeticiones = {}
    for palabra in PALABRA.findall("\n".join(codigo)):
        repeticiones[palabra] = repeticiones.get(palabra, 0) + 1
    return repeticiones


def _solo_codigo(lineas, lenguaje):
    codigo = []
    for linea in lineas:
        partes = []
        for parte, es_codigo in separar_codigo(linea, lenguaje):
            if es_codigo:
                partes.append(parte)
        codigo.append(" ".join(partes))
    return codigo


def _quitar_mayusculas(lineas, lenguaje, conocidas, de_texto):
    minusculas = set()
    for palabra in PALABRA.findall("\n".join(_solo_codigo(lineas, lenguaje))):
        if palabra.islower():
            minusculas.add(palabra)
    nuevas = []
    for k, linea in enumerate(lineas):
        primera = PALABRA.search(linea)
        if k in de_texto:
            primera = None
        if primera is not None and linea[: primera.start()].strip() == "":
            palabra = primera.group()
            minuscula = palabra[0].lower() + palabra[1:]
            capitalizada = palabra[0].isupper() and palabra not in conocidas
            if capitalizada and (minuscula in minusculas or minuscula in conocidas):
                linea = linea[: primera.start()] + minuscula + linea[primera.end() :]
        nuevas.append(linea)
    return nuevas


def _limite(palabra):
    if len(palabra) <= 5:
        return 1
    return 2


def _difieren_en_numero(a, b):
    sin_numeros_a = a.rstrip("0123456789")
    sin_numeros_b = b.rstrip("0123456789")
    return a != b and sin_numeros_a == sin_numeros_b


def _propia_cercana(palabra, veces):
    mejor = None
    menor = None
    empate = False
    for propia in veces:
        if len(propia) < 3 or veces[propia] < 2:
            continue
        if _difieren_en_numero(palabra, propia):
            continue
        valor = distancia_letras(palabra, propia)
        if menor is None or valor < menor:
            menor = valor
            mejor = propia
            empate = False
        elif valor == menor:
            empate = True
    if menor is None or menor > _limite(palabra) or empate:
        return None
    return mejor


def _corregir_palabras(linea, lenguaje, conocidas, veces):
    partes = []
    inicio = 0
    for encontrada in PALABRA.finditer(linea):
        palabra = encontrada.group()
        siguiente = _palabra_siguiente(linea, encontrada.end())
        nueva = None
        desconocida = palabra not in veces and palabra not in conocidas
        compuesta = _es_compuesta(linea, encontrada.start(), encontrada.end())
        if desconocida and not compuesta and len(palabra) >= 3:
            nueva = _propia_cercana(palabra, veces)
            if nueva is None:
                nueva = separar_pegada(palabra, lenguaje, veces, siguiente)
            if nueva is None:
                nueva = palabra_cercana(palabra, conocidas)
        partes.append(linea[inicio : encontrada.start()])
        partes.append(nueva if nueva is not None else palabra)
        inicio = encontrada.end()
    partes.append(linea[inicio:])
    return "".join(partes)


def _palabra_siguiente(linea, posicion):
    encontrada = PALABRA.match(linea[posicion:].lstrip())
    if encontrada is None:
        return None
    return encontrada.group()


def separar_pegada(palabra, lenguaje, veces, siguiente=None):
    funciones = FUNCIONES_COMUNES[lenguaje]
    reservadas = PALABRAS_RESERVADAS[lenguaje]
    for inicio in sorted(PEGADAS[lenguaje], key=len, reverse=True):
        resto = palabra[len(inicio) :]
        if not palabra.startswith(inicio) or resto == "":
            continue
        letra = len(resto) == 1 and resto.isalpha()
        if letra and siguiente is not None and siguiente not in reservadas:
            letra = False
        if letra or resto in veces or resto in funciones:
            return inicio + " " + resto
    return None


def _es_compuesta(linea, inicio, fin):
    antes = linea[inicio - 1] if inicio > 0 else ""
    despues = linea[fin] if fin < len(linea) else ""
    palabra = linea[inicio:fin]
    pegada = antes in ["_", "-"] or despues in ["_", "-"]
    return pegada or palabra.startswith("_") or palabra.endswith("_")


def _quitar_espacios(parte, lenguaje):
    parte = re.sub(r"\s+([)\],:;.])", r"\1", parte)
    parte = re.sub(r"([(\[.])\s+", r"\1", parte)
    partes = []
    inicio = 0
    for encontrada in re.finditer(r"([A-Za-z0-9_]+)\s+([(\[])", parte):
        nombre = encontrada.group(1)
        partes.append(parte[inicio : encontrada.start()])
        partes.append(_unir_llamada(nombre, encontrada.group(2), lenguaje))
        inicio = encontrada.end()
    partes.append(parte[inicio:])
    return "".join(partes)


def _unir_llamada(nombre, signo, lenguaje):
    if nombre in PALABRAS_RESERVADAS[lenguaje]:
        return nombre + " " + signo
    return nombre + signo


def _unir_operadores(linea, lenguaje):
    dobles = []
    for operador in OPERADORES[lenguaje]:
        if len(operador) == 2:
            dobles.append(operador)
    for operador in dobles:
        separado = operador[0] + " " + operador[1]
        linea = linea.replace(separado, operador)
    return linea


def _sin_espacios(texto):
    return "".join(texto.split()).lower().replace("'", '"')


def _sangria(linea):
    return linea[: len(linea) - len(linea.lstrip())]


def _parecida(linea, modelo, maximo):
    return distancia_letras(_sin_espacios(linea), _sin_espacios(modelo)) <= maximo


def _plantilla_cercana(linea, lenguaje):
    for plantilla in PLANTILLAS[lenguaje]:
        if _sin_espacios(linea) == _sin_espacios(plantilla):
            return linea
    for plantilla in PLANTILLAS[lenguaje]:
        if _parecida(linea, plantilla, len(_sin_espacios(plantilla)) * 0.4):
            return _sangria(linea) + plantilla
    return linea


def _aplicar_plantillas(lineas, lenguaje, de_texto):
    nuevas = []
    for k, linea in enumerate(lineas):
        if k not in de_texto and linea.strip() != "":
            linea = _plantilla_cercana(linea, lenguaje)
        nuevas.append(linea)
    texto = _sin_espacios("\n".join(nuevas))
    if lenguaje == "python" and _sin_espacios(PLANTILLAS["python"][0]) in texto:
        nuevas = _corregir_main(nuevas, de_texto)
    return nuevas


def _corregir_main(lineas, de_texto):
    nuevas = list(lineas)
    definido = "def main(" in "\n".join(nuevas)
    for k, linea in enumerate(nuevas):
        if not definido and k not in de_texto and _parecida(linea, "def main():", 2):
            nuevas[k] = _sangria(linea) + "def main():"
            definido = True
    llamada = _sin_espacios(PLANTILLAS["python"][0])
    for k in range(1, len(nuevas)):
        despues = _sin_espacios(nuevas[k - 1]) == llamada
        if despues and _parecida(nuevas[k], "main()", 3):
            nuevas[k] = _sangria(nuevas[k]) + "main()"
    return nuevas


def _unir_guiones(parte, conocidas, veces):
    parte = re.sub(r"(?<=\w)[\u2014\u2013](?=\w)", "_", parte)
    partes = []
    inicio = 0
    for encontrada in re.finditer(r"\b([A-Za-z_]\w*)-([A-Za-z_]\w*)\b", parte):
        unida = encontrada.group(1) + "_" + encontrada.group(2)
        partes.append(parte[inicio : encontrada.start()])
        cercana = _propia_cercana(unida, veces)
        if unida in veces or unida in conocidas:
            partes.append(unida)
        elif cercana is not None:
            partes.append(cercana)
        else:
            partes.append(encontrada.group())
        inicio = encontrada.end()
    partes.append(parte[inicio:])
    return "".join(partes)


def _corregir_in(parte, lenguaje):
    if lenguaje != "python":
        return parte
    return re.sub(r"\b(for\s+\w+\s+)(?!in\b)[A-Za-z]{1,2}(\s+)", r"\1in\2", parte)
