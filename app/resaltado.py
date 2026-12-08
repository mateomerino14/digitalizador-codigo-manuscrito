import difflib
import html
import re

UMBRAL_CONFIANZA = 80
PIEZA = re.compile(r"\w+|\s+|[^\w\s]+")


def _vecina(piezas, posicion):
    for k in range(posicion, len(piezas)):
        if piezas[k].strip() != "":
            return k
    for k in range(posicion - 1, -1, -1):
        if piezas[k].strip() != "":
            return k
    return None


def _juntar(piezas, marcas):
    partes = []
    for pieza, marca in zip(piezas, marcas):
        if len(partes) > 0 and partes[-1][1] == marca:
            partes[-1] = (partes[-1][0] + pieza, marca)
        else:
            partes.append((pieza, marca))
    return partes


def partes_cambiadas(antes, despues):
    viejas = PIEZA.findall(antes)
    nuevas = PIEZA.findall(despues)
    marcas = [False] * len(nuevas)
    comparador = difflib.SequenceMatcher(None, viejas, nuevas, autojunk=False)
    for tipo, _, _, inicio, fin in comparador.get_opcodes():
        if tipo == "replace" or tipo == "insert":
            for k in range(inicio, fin):
                marcas[k] = nuevas[k].strip() != ""
        elif tipo == "delete":
            k = _vecina(nuevas, inicio)
            if k is not None:
                marcas[k] = True
    return _juntar(nuevas, marcas)


def lineas_dudosas(lineas):
    dudosas = set()
    for numero, linea in enumerate(lineas, start=1):
        if linea.confianza is not None and linea.confianza < UMBRAL_CONFIANZA:
            dudosas.add(numero)
    return dudosas


def html_corregido(texto, cambios, lineas):
    antes = {}
    for cambio in cambios:
        antes[cambio["linea"]] = cambio["antes"]
    dudosas = lineas_dudosas(lineas)
    filas = ""
    for numero, linea in enumerate(texto.split("\n"), start=1):
        if numero in antes:
            partes = partes_cambiadas(antes[numero], linea)
        else:
            partes = [(linea, False)]
        if numero in dudosas:
            clase = "baja"
            marca = '<span class="aviso">!</span>'
        else:
            clase = ""
            marca = " "
        fila = f'<span class="numero">{numero:>3}</span>{marca} '
        for parte, cambiada in partes:
            pedazo = html.escape(parte)
            if cambiada:
                pedazo = f'<span class="cambio">{pedazo}</span>'
            fila += pedazo
        filas += f'<div class="{clase}">{fila}</div>'
    return f'<div class="codigo">{filas}</div>'
