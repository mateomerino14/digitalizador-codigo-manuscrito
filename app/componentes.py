from pathlib import Path

import streamlit as st

CSS = Path(__file__).parent / "estilos.css"

ENCABEZADO = """
<div class="encabezado">
  <div class="logo">&lt;/&gt;</div>
  <div>
    <div class="titulo">Digitalizador de código manuscrito</div>
    <div class="subtitulo">Modalidad Tesis - Mateo Alejandro Merino Vidal</div>
  </div>
</div>
"""

LEYENDA = """
<div class="leyenda">
  <span class="chip chip-ok">Corregido</span>
  <span class="chip chip-revisar">Baja confianza</span>
</div>
"""

INICIO = """
<div class="vacio">
  <h3>Carga la foto de un examen</h3>
  Desde el panel de la izquierda carga la imagen, elige el lenguaje y presiona
  Reconocer. La foto se reconoce mejor si:
  <ul>
    <li>Está tomada de frente.</li>
    <li>Tiene luz pareja, sin sombras fuertes.</li>
    <li>Muestra una sola hoja, escrita con tinta negra o azul.</li>
  </ul>
</div>
"""


def estilos():
    css = CSS.read_text(encoding="utf-8")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def encabezado():
    st.markdown(ENCABEZADO, unsafe_allow_html=True)


def tarjetas(datos):
    html = ""
    for rotulo, valor in datos:
        html += '<div class="tarjeta">'
        html += f'<div class="rotulo">{rotulo}</div>'
        html += f'<div class="valor">{valor}</div>'
        html += "</div>"
    st.markdown(f'<div class="tarjetas">{html}</div>', unsafe_allow_html=True)


def leyenda():
    st.markdown(LEYENDA, unsafe_allow_html=True)


def inicio():
    st.markdown(INICIO, unsafe_allow_html=True)


def _fila(etapa, estado):
    if estado == "hecha":
        return f'<div class="etapa hecha"><span class="icono">✓</span>{etapa}</div>'
    if estado == "actual":
        icono = '<span class="icono girando"></span>'
        return f'<div class="etapa actual">{icono}{etapa}...</div>'
    return f'<div class="etapa"><span class="icono">○</span>{etapa}</div>'


def progreso(zona, archivo, etapas, actual):
    filas = ""
    for k in range(len(etapas)):
        if k < actual:
            filas += _fila(etapas[k], "hecha")
        elif k == actual:
            filas += _fila(etapas[k], "actual")
        else:
            filas += _fila(etapas[k], "pendiente")
    porcentaje = round(100 * actual / len(etapas))
    if actual >= len(etapas):
        titulo = "Listo"
    else:
        titulo = "Procesando la imagen"
    html = '<div class="progreso">'
    html += f'<div class="progreso-titulo">{titulo}<span>{porcentaje}%</span></div>'
    html += f'<div class="barra"><div style="width: {porcentaje}%"></div></div>'
    html += f'<div class="archivo">{archivo}</div>'
    html += filas
    html += "</div>"
    zona.markdown(html, unsafe_allow_html=True)
