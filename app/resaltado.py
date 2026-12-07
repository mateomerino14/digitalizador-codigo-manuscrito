import difflib
import html
import re

UMBRAL_CONFIANZA = 80
PIEZA = re.compile(r"\w+|\s+|[^\w\s]+")
ESTILO = """<style>
.codigo {font-family: monospace; font-size: 14px; line-height: 1.5;
    background: #f6f8fa; padding: 12px; border-radius: 6px; white-space: pre;
    overflow-x: auto;}
.codigo .baja {background: #fff3cd;}
.codigo .cambio {background: #c8f0d0; font-weight: bold;}
.codigo .numero {color: #999; user-select: none;}
</style>"""


def partes_cambiadas(antes, despues):
    viejas = PIEZA.findall(antes)
    nuevas = PIEZA.findall(despues)
    marcas = [False] * len(nuevas)
    comparador = difflib.SequenceMatcher(None, viejas, nuevas, autojunk=False)
    for etiqueta, _, _, inicio, fin in comparador.get_opcodes():
        if etiqueta in ["replace", "insert"]:
            for k in range(inicio, fin):
                marcas[k] = nuevas[k].strip() != ""
        elif etiqueta == "delete":
            vecina = _pieza_vecina(nuevas, inicio)
            if vecina is not None:
                marcas[vecina] = True
    return _juntar_partes(nuevas, marcas)


def _pieza_vecina(nuevas, posicion):
    for k in range(posicion, len(nuevas)):
        if nuevas[k].strip() != "":
            return k
    for k in range(posicion - 1, -1, -1):
        if nuevas[k].strip() != "":
            return k
    return None


def _juntar_partes(piezas, marcas):
    partes = []
    for pieza, marca in zip(piezas, marcas):
        if len(partes) > 0 and partes[-1][1] == marca:
            partes[-1] = (partes[-1][0] + pieza, marca)
        else:
            partes.append((pieza, marca))
    return partes


def lineas_dudosas(lineas):
    dudosas = set()
    for numero, linea in enumerate(lineas, start=1):
        if linea.confianza is not None and linea.confianza < UMBRAL_CONFIANZA:
            dudosas.add(numero)
    return dudosas


def html_corregido(texto, cambios, lineas):
    antes_de = {}
    for cambio in cambios:
        antes_de[cambio["linea"]] = cambio["antes"]
    dudosas = lineas_dudosas(lineas)
    filas = []
    for numero, linea in enumerate(texto.split("\n"), start=1):
        if numero in antes_de:
            partes = partes_cambiadas(antes_de[numero], linea)
        else:
            partes = [(linea, False)]
        contenido = f'<span class="numero">{numero:>3}  </span>'
        for parte, cambiada in partes:
            seguro = html.escape(parte)
            if cambiada:
                seguro = f'<span class="cambio">{seguro}</span>'
            contenido = contenido + seguro
        clase = "baja" if numero in dudosas else ""
        filas.append(f'<div class="{clase}">{contenido}</div>')
    return ESTILO + '<div class="codigo">' + "".join(filas) + "</div>"
