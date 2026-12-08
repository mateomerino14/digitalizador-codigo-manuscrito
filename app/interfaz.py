import tempfile
import time
from pathlib import Path

import streamlit as st
from PIL import UnidentifiedImageError

from app.componentes import encabezado, estilos, inicio, leyenda, progreso, tarjetas
from app.resaltado import html_corregido, lineas_dudosas
from corrector.servicio import corregir
from transcriptor import servicio

HERRAMIENTAS = {"tesseract": "Tesseract", "paddleocr": "PaddleOCR", "trocr": "TrOCR"}
EXTENSIONES = {"Python": "py", "Java": "java"}


def disponibles():
    lista = []
    for nombre, estado in servicio.motores_disponibles().items():
        if estado == "listo":
            lista.append(nombre)
        else:
            st.caption(f"{HERRAMIENTAS[nombre]} no disponible: {estado}")
    return lista


def etiqueta(herramienta):
    if herramienta == "paddleocr":
        return "PaddleOCR (recomendada)"
    return HERRAMIENTAS[herramienta]


def elegida(lista):
    if "paddleocr" in lista:
        return lista.index("paddleocr")
    return 0


def reconocer(archivo, herramienta, limpiar, avisar):
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as carpeta:
        ruta = Path(carpeta) / archivo.name
        ruta.write_bytes(archivo.getvalue())
        return servicio.reconocer(ruta, herramienta, limpiar, avisar)


def procesar(archivo, herramienta, lenguaje, limpiar):
    etapas = ["Orientando, iluminando y enderezando la imagen"]
    if limpiar:
        etapas.append("Limpiando la cuadrícula del papel")
    etapas.append(f"Reconociendo el texto con {HERRAMIENTAS[herramienta]}")
    etapas.append("Corrigiendo e indentando el código")
    zona = st.empty()

    def avisar(mensaje):
        actual = 0
        for k in range(len(etapas)):
            if etapas[k].startswith(mensaje):
                actual = k
        progreso(zona, archivo.name, etapas, actual)

    try:
        progreso(zona, archivo.name, etapas, 0)
        resultado = reconocer(archivo, herramienta, limpiar, avisar)
        avisar("Corrigiendo")
        texto, cambios = corregir(resultado, lenguaje)
        progreso(zona, archivo.name, etapas, len(etapas))
        time.sleep(1.2)
    except UnidentifiedImageError:
        zona.empty()
        st.sidebar.error("El archivo no es una imagen válida.")
        return
    except (ValueError, RuntimeError) as error:
        zona.empty()
        st.sidebar.error(str(error))
        return
    zona.empty()
    st.session_state["imagen"] = archivo.getvalue()
    st.session_state["nombre"] = Path(archivo.name).stem
    st.session_state["resultado"] = resultado
    st.session_state["lenguaje"] = lenguaje
    st.session_state["corregido"] = texto
    st.session_state["cambios"] = cambios
    st.session_state["version"] = st.session_state.get("version", 0) + 1


def barra_lateral():
    st.sidebar.markdown("### Imagen del examen")
    archivo = st.sidebar.file_uploader(
        "Imagen del código", type=["jpg", "jpeg", "png"], label_visibility="collapsed"
    )
    st.sidebar.caption("JPG o PNG, hasta 20 MB")
    with st.sidebar:
        lista = disponibles()
    herramienta = st.sidebar.selectbox(
        "Herramienta", lista, index=elegida(lista), format_func=etiqueta
    )
    lenguaje = st.sidebar.selectbox("Lenguaje", ["Python", "Java"])
    marcada = herramienta == "tesseract"
    limpiar = st.sidebar.checkbox("Limpiar la imagen", value=marcada)
    if not st.sidebar.button("Reconocer", type="primary", width="stretch"):
        return
    if archivo is None:
        st.sidebar.warning("Primero carga una imagen.")
        return
    procesar(archivo, herramienta, lenguaje, limpiar)


def tabla_cambios(cambios):
    filas = []
    for cambio in cambios:
        fila = {"línea": cambio["linea"]}
        fila["antes"] = cambio["antes"].strip()
        fila["después"] = cambio["despues"].strip()
        filas.append(fila)
    return filas


def tabla_posiciones(resultado):
    filas = []
    for linea in resultado.lineas:
        filas.append({"x": linea.x, "y": linea.y, "texto": linea.texto})
    return filas


def revision():
    if "corregido" not in st.session_state:
        inicio()
        return
    resultado = st.session_state["resultado"]
    cambios = st.session_state["cambios"]
    herramienta = HERRAMIENTAS[resultado.motor]
    datos = []
    datos.append(("Líneas", len(resultado.lineas)))
    datos.append((f"Tiempo con {herramienta}", f"{resultado.segundos:.1f} s"))
    datos.append(("Corregidas", len(cambios)))
    datos.append(("Baja confianza", len(lineas_dudosas(resultado.lineas))))
    tarjetas(datos)
    leyenda()
    columnas = st.columns([4, 5, 5])
    with columnas[0]:
        st.write("Imagen original")
        st.image(st.session_state["imagen"])
    with columnas[1]:
        st.write("Tal como se reconoció")
        html = html_corregido(resultado.texto, [], resultado.lineas)
        st.markdown(html, unsafe_allow_html=True)
    with columnas[2]:
        st.write("Corregido e indentado")
        html = html_corregido(st.session_state["corregido"], cambios, resultado.lineas)
        st.markdown(html, unsafe_allow_html=True)
    if len(cambios) > 0:
        with st.expander(f"Cambios del componente corrector ({len(cambios)})"):
            st.dataframe(tabla_cambios(cambios), hide_index=True)
    descarga()
    with st.expander("Detalles técnicos"):
        st.write("Posición de cada línea en la imagen")
        st.dataframe(tabla_posiciones(resultado), hide_index=True)


def descarga():
    st.markdown("#### Código final")
    clave = f"editado_{st.session_state['version']}"
    aviso = "Puedes editarlo antes de descargarlo, "
    aviso += "los cambios se guardan al hacer clic fuera del cuadro"
    st.text_area(aviso, st.session_state["corregido"], height=240, key=clave)
    extension = EXTENSIONES[st.session_state["lenguaje"]]
    salida = st.session_state["nombre"] + "_corregido." + extension
    columnas = st.columns([1, 2])
    with columnas[0]:
        texto = st.session_state[clave]
        boton = f"Descargar {salida}"
        icono = ":material/download:"
        st.download_button(
            boton, texto, salida, icon=icono, type="primary", width="stretch"
        )


def pendiente(componente):
    st.info(f"Esta sección se habilitará con el componente {componente}.")


def main():
    st.set_page_config(page_title="Digitalizador de código manuscrito", layout="wide")
    estilos()
    encabezado()
    barra_lateral()
    pestanas = st.tabs(["Revisión", "Evaluar", "Historial"])
    with pestanas[0]:
        revision()
    with pestanas[1]:
        pendiente("evaluador")
    with pestanas[2]:
        pendiente("evaluador")


main()
