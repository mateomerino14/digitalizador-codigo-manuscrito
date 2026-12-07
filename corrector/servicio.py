from corrector.indentacion import indentar
from corrector.lexico import corregir_texto


# Indenta, corrige el texto reconocido
def corregir(resultado, lenguaje):
    lenguaje = lenguaje.lower()
    if lenguaje not in ["python", "java"]:
        raise ValueError(f"lenguaje no soportado: {lenguaje}")
    indentado = indentar(resultado.lineas, lenguaje)
    return corregir_texto(indentado, lenguaje)
