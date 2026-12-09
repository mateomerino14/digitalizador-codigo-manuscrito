# Digitalizador de código manuscrito

Prototipo para la digitalización de código fuente manuscrito mediante reconocimiento de escritura y corrección léxica, desarrollado como Tesis en la Carrera de Ingeniería Informática de la FCyT-UMSS.

## Componentes

- `transcriptor`: convierte imágenes de código manuscrito en texto con Tesseract, PaddleOCR o TrOCR, a través de un motor para cada herramienta.
- `corrector`: reconstruye la indentación y corrige errores léxicos comparando el texto con las palabras reservadas, funciones comunes y operadores de Java y Python.
- `evaluador`: calcula el CER y el WER del texto reconocido.
- `comun`: clases `Linea` y `Resultado`, que comparten los componentes.
- `app`: interfaz en Streamlit.

## Instalación

1. Instalar Python 3.10 o superior y Tesseract OCR.
2. Crear y activar un entorno virtual.
3. Instalar las dependencias con `pip install -r requirements.txt`.

## Uso

Interfaz:

    python -m streamlit run app/interfaz.py

Prueba piloto, con las imágenes y sus textos de referencia en `datos/piloto/python` y `datos/piloto/java`:

    python piloto.py

## Pruebas

    python -m pytest
