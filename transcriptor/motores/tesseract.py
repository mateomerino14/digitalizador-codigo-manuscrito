import shutil
import time

from comun.resultados import Linea, Resultado
from transcriptor.motores.base import MotorHTR


class MotorTesseract(MotorHTR):
    nombre = "tesseract"

    def disponible(self):
        if shutil.which("tesseract") is None:
            return False, "tesseract no esta instalado o no esta en el PATH"
        try:
            import pytesseract  # noqa: F401
        except ImportError:
            return False, "falta instalar pytesseract"
        return True, ""

    def reconocer(self, ruta):
        import pytesseract
        from PIL import Image

        inicio = time.perf_counter()
        imagen = Image.open(ruta)
        formato = pytesseract.Output.DICT
        datos = pytesseract.image_to_data(imagen, output_type=formato)
        lineas = self._agrupar_lineas(datos)
        textos = []
        for linea in lineas:
            textos.append(linea.texto)
        texto = "\n".join(textos)
        segundos = time.perf_counter() - inicio
        return Resultado(self.nombre, texto, lineas, segundos)

    def _agrupar_lineas(self, datos):
        grupos = {}
        for i in range(len(datos["text"])):
            if datos["text"][i].strip() == "":
                continue
            clave = (datos["block_num"][i], datos["par_num"][i], datos["line_num"][i])
            if clave not in grupos:
                grupos[clave] = []
            grupos[clave].append(i)
        lineas = []
        for indices in grupos.values():
            lineas.append(self._unir_grupo(datos, indices))
        lineas.sort(key=self._altura)
        return lineas

    def _unir_grupo(self, datos, indices):
        palabras = []
        izquierdas = []
        alturas = []
        suma_confianza = 0
        for i in indices:
            palabras.append(datos["text"][i])
            izquierdas.append(datos["left"][i])
            alturas.append(datos["top"][i])
            suma_confianza += float(datos["conf"][i])
        texto = " ".join(palabras)
        confianza = suma_confianza / len(indices)
        return Linea(texto, min(izquierdas), min(alturas), confianza)

    def _altura(self, linea):
        return linea.y
