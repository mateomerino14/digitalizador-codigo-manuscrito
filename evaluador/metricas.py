# Levenshtein
def distancia(a, b):
    anterior = list(range(len(b) + 1))
    for i, x in enumerate(a, start=1):
        actual = [i]
        for j, y in enumerate(b, start=1):
            if x == y:
                costo = 0
            else:
                costo = 1
            borrar = anterior[j] + 1
            agregar = actual[j - 1] + 1
            cambiar = anterior[j - 1] + costo
            actual.append(min(borrar, agregar, cambiar))
        anterior = actual
    return anterior[-1]


# Error de caracteres
def cer(referencia, reconocido):
    if not referencia:
        raise ValueError("la referencia esta vacia")
    resultado = distancia(referencia, reconocido) / len(referencia)
    return resultado


# Error de palabras
def wer(referencia, reconocido):
    palabras = referencia.split()
    if not palabras:
        raise ValueError("la referencia esta vacia")
    resultado = distancia(palabras, reconocido.split()) / len(palabras)
    return resultado
