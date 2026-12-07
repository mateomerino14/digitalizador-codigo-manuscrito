import tempfile
from pathlib import Path

import streamlit as st
from PIL import UnidentifiedImageError

from app.resaltado import UMBRAL_CONFIANZA, html_corregido, lineas_dudosas
from corrector.servicio import corregir
from transcriptor import servicio

MOTORES = {"tesseract": "Tesseract", "paddleocr": "PaddleOCR", "trocr": "TrOCR"}
LENGUAJES = {"Python": "py", "Java": "java"}
ESTILO = (
    "<style>[data-testid='stFileUploaderDropzoneInstructions'] {display: none}</style>"
)


def motores_listos():
    listos = []
    for nombre, estado in servicio.motores_disponibles().items():
        if estado == "listo":
            listos.append(nombre)
        else:
            st.caption(f"{MOTORES[nombre]} no disponible: {estado}")
    return listos


def reconocer_imagen(archivo, motor, limpiar):
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as carpeta:
        ruta = Path(carpeta) / archivo.name
        ruta.write_bytes(archivo.getvalue())
        return servicio.reconocer(ruta, motor, limpiar)


def predeterminado(listos):
    if "paddleocr" in listos:
        return listos.index("paddleocr")
    return 0


def posiciones(resultado):
    filas = []
    for linea in resultado.lineas:
        filas.append({"x": linea.x, "y": linea.y, "texto": linea.texto})
    return filas


def mostrar_opciones():
    archivo = st.file_uploader("Imagen del código", type=["jpg", "jpeg", "png"])
    st.caption("Formatos permitidos (JPG, PNG), hasta 20 MB")
    listos = motores_listos()
    motor = st.selectbox(
        "Herramienta",
        listos,
        index=predeterminado(listos),
        format_func=MOTORES.get,
    )
    lenguaje = st.selectbox("Lenguaje", ["Python", "Java"])
    limpiar = st.checkbox("Limpiar la imagen", value=True)
    if not st.button("Reconocer", type="primary"):
        return
    if archivo is None:
        st.warning("Primero carga una imagen.")
        return
    if motor is None:
        st.error("No hay ninguna herramienta disponible.")
        return
    try:
        with st.spinner("Reconociendo la imagen..."):
            resultado = reconocer_imagen(archivo, motor, limpiar)
    except UnidentifiedImageError:
        st.error("El archivo no es una imagen válida.")
        return
    except (ValueError, RuntimeError) as error:
        st.error(str(error))
        return
    texto, cambios = corregir(resultado, lenguaje)
    st.session_state["imagen"] = archivo.getvalue()
    st.session_state["resultado"] = resultado
    st.session_state["lenguaje"] = lenguaje
    st.session_state["corregido"] = texto
    st.session_state["cambios"] = cambios
    st.session_state["version"] = st.session_state.get("version", 0) + 1


def mostrar_resultado():
    if "resultado" not in st.session_state:
        st.write("Carga una imagen y presiona Reconocer.")
        return
    resultado = st.session_state["resultado"]
    lenguaje = st.session_state["lenguaje"]
    imagen, texto = st.columns(2)
    with imagen:
        st.write("Imagen cargada")
        st.image(st.session_state["imagen"])
    with texto:
        st.write("Texto reconocido")
        st.code(resultado.texto, language=lenguaje.lower())
        st.download_button(
            "Descargar el código",
            resultado.texto,
            file_name=f"codigo.{LENGUAJES[lenguaje]}",
        )
    lineas, tiempo, herramienta = st.columns(3)
    lineas.metric("Líneas", len(resultado.lineas))
    tiempo.metric("Tiempo", f"{resultado.segundos:.1f} s")
    herramienta.metric("Herramienta", MOTORES[resultado.motor])
    st.write("Posición de cada línea")
    st.dataframe(posiciones(resultado), hide_index=True)


def mostrar_comparacion(resultado, lenguaje):
    original, corregido = st.columns(2)
    with original:
        st.write("Tal como se reconoció")
        st.code(resultado.texto, language=lenguaje.lower())
    with corregido:
        st.write("Corregido e indentado")
        html = html_corregido(
            st.session_state["corregido"], st.session_state["cambios"], resultado.lineas
        )
        st.markdown(html, unsafe_allow_html=True)
        st.caption(
            "En verde las palabras que cambió el componente corrector, "
            f"en amarillo las líneas reconocidas con menos de {UMBRAL_CONFIANZA}% "
            "de confianza."
        )


def filas_de_cambios(cambios):
    filas = []
    for cambio in cambios:
        filas.append(
            {
                "línea": cambio["linea"],
                "antes": cambio["antes"].strip(),
                "después": cambio["despues"].strip(),
            }
        )
    return filas


def mostrar_correccion():
    if "corregido" not in st.session_state:
        st.write("Primero reconoce una imagen en la pestaña Reconocer.")
        return
    resultado = st.session_state["resultado"]
    lenguaje = st.session_state["lenguaje"]
    cambios = st.session_state["cambios"]
    mostrar_comparacion(resultado, lenguaje)
    cambiadas, dudosas, idioma = st.columns(3)
    cambiadas.metric("Líneas corregidas", len(cambios))
    dudosas.metric("Líneas dudosas", len(lineas_dudosas(resultado.lineas)))
    idioma.metric("Lenguaje", lenguaje)
    if len(cambios) > 0:
        st.write("Cambios del componente corrector")
        st.dataframe(filas_de_cambios(cambios), hide_index=True)
    editado = st.text_area(
        "Código final, puedes editarlo antes de descargarlo",
        st.session_state["corregido"],
        height=300,
        key=f"editado_{st.session_state['version']}",
    )
    st.download_button(
        "Descargar el código corregido",
        editado,
        file_name=f"codigo.{LENGUAJES[lenguaje]}",
    )


def mostrar_pendiente(componente):
    st.write(f"Esta sección se habilitará con el componente {componente}.")


def main():
    st.set_page_config(page_title="Digitalizador de código manuscrito", layout="wide")
    st.markdown(ESTILO, unsafe_allow_html=True)
    st.title("Digitalizador de código manuscrito")
    reconocer, correccion, evaluacion, historial = st.tabs(
        ["Reconocer", "Corregir", "Evaluar", "Historial"]
    )
    with reconocer:
        opciones, resultado = st.columns([1, 2])
        with opciones:
            mostrar_opciones()
        with resultado:
            mostrar_resultado()
    with correccion:
        mostrar_correccion()
    with evaluacion:
        mostrar_pendiente("evaluador")
    with historial:
        mostrar_pendiente("evaluador")


main()
