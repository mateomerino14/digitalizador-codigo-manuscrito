import re

from corrector.vocabulario import OPERADORES, PALABRAS_RESERVADAS, palabras_conocidas

PALABRA = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
DEFINICIONES = {"def", "class", "for", "import", "as"}
COMENTARIO = {"python": "#", "java": "//"}
ASIGNACION = re.compile(r"([A-Za-z_][A-Za-z0-9_]*)\s*=(?!=)")
SIGNOS_DE_CODIGO = "()[]{}=:;"


# Corrige las palabras y operadores de cada linea del texto
def corregir_texto(texto, lenguaje):
    conocidas = palabras_conocidas(lenguaje)
    originales = texto.split("\n")
    de_texto = lineas_de_texto(originales)
    lineas = _quitar_mayusculas(originales, lenguaje, conocidas, de_texto)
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
                parte = _corregir_palabras(parte, conocidas, veces)
            partes.append(parte)
        corregida = "".join(partes)
        original = originales[numero - 1]
        if corregida != original:
            cambios.append({"linea": numero, "antes": original, "despues": corregida})
        corregidas.append(corregida)
    return "\n".join(corregidas), cambios


# Palabra conocida mas parecida, o None si ninguna es cercana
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


# Levenshtein que cuenta como un solo error dos letras intercambiadas
def distancia_letras(a, b):
    filas = []
    for i in range(len(a) + 1):
        filas.append([0] * (len(b) + 1))
    for i in range(len(a) + 1):
        filas[i][0] = i
    for j in range(len(b) + 1):
        filas[0][j] = j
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


# Lineas de docstrings y descripciones, que no se corrigen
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


# Separa la linea en codigo y en textos entre comillas o comentarios
def separar_codigo(linea, lenguaje):
    partes = []
    actual = ""
    comilla = None
    k = 0
    while k < len(linea):
        letra = linea[k]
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
        k = k + 1
    partes.append((actual, comilla is None))
    return _sin_vacias(partes)


def _sin_vacias(partes):
    llenas = []
    for parte, es_codigo in partes:
        if parte != "":
            llenas.append((parte, es_codigo))
    return llenas


# Veces que aparece cada palabra que el estudiante definio o repitio
def _palabras_propias(lineas, lenguaje, de_texto):
    codigo = []
    for k, linea in enumerate(_solo_codigo(lineas, lenguaje)):
        if k not in de_texto:
            codigo.append(linea)
    candidatas = []
    for linea in codigo:
        palabras = PALABRA.findall(linea)
        for k in range(len(palabras) - 1):
            if palabras[k] in DEFINICIONES:
                candidatas.append(palabras[k + 1])
        for asignada in ASIGNACION.findall(linea):
            candidatas.append(asignada)
    repeticiones = {}
    todas = PALABRA.findall("\n".join(codigo))
    for palabra in todas:
        repeticiones[palabra] = repeticiones.get(palabra, 0) + 1
    for palabra in todas:
        if repeticiones[palabra] >= 2:
            candidatas.append(palabra)
    veces = {}
    for palabra in candidatas:
        if palabra in veces:
            continue
        una_vez = repeticiones[palabra] == 1
        if una_vez and _propia_cercana(palabra, veces) is not None:
            continue
        veces[palabra] = repeticiones[palabra]
    return veces


def _solo_codigo(lineas, lenguaje):
    codigo = []
    for linea in lineas:
        partes = []
        for parte, es_codigo in separar_codigo(linea, lenguaje):
            if es_codigo:
                partes.append(parte)
        codigo.append(" ".join(partes))
    return codigo


# Quita la mayuscula que la herramienta puso al inicio de la linea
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


# Nombres como nota1 y nota2, que son variables distintas
def _difieren_en_numero(a, b):
    sin_numeros_a = a.rstrip("0123456789")
    sin_numeros_b = b.rstrip("0123456789")
    return a != b and sin_numeros_a == sin_numeros_b


# Variable del estudiante mas parecida, o None si ninguna es cercana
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


def _corregir_palabras(linea, conocidas, veces):
    partes = []
    inicio = 0
    for encontrada in PALABRA.finditer(linea):
        palabra = encontrada.group()
        nueva = None
        desconocida = palabra not in veces and palabra not in conocidas
        compuesta = _es_compuesta(linea, encontrada.start(), encontrada.end())
        if desconocida and not compuesta and len(palabra) >= 3:
            nueva = _propia_cercana(palabra, veces)
            if nueva is None:
                nueva = palabra_cercana(palabra, conocidas)
        partes.append(linea[inicio : encontrada.start()])
        partes.append(nueva if nueva is not None else palabra)
        inicio = encontrada.end()
    partes.append(linea[inicio:])
    return "".join(partes)


# Parte de un nombre como turn_around, que la herramienta lee con - o _
def _es_compuesta(linea, inicio, fin):
    antes = linea[inicio - 1] if inicio > 0 else ""
    despues = linea[fin] if fin < len(linea) else ""
    palabra = linea[inicio:fin]
    pegada = antes in "_-" and antes != "" or despues in "_-" and despues != ""
    return pegada or palabra.startswith("_") or palabra.endswith("_")


# Quita los espacios que la herramienta dejo junto a los signos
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


# Une un nombre con su parentesis o corchete, salvo en if, while y similares
def _unir_llamada(nombre, signo, lenguaje):
    if nombre in PALABRAS_RESERVADAS[lenguaje]:
        return nombre + " " + signo
    return nombre + signo


# Junta los operadores que la herramienta separo con un espacio, como "= ="
def _unir_operadores(linea, lenguaje):
    dobles = []
    for operador in OPERADORES[lenguaje]:
        if len(operador) == 2:
            dobles.append(operador)
    for operador in dobles:
        separado = operador[0] + " " + operador[1]
        linea = linea.replace(separado, operador)
    return linea