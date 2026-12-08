import time

from PIL import Image

from comun.resultados import Linea, Resultado
from transcriptor.motores.base import MotorHTR
from transcriptor.preprocesamiento import limpiar
from transcriptor.segmentacion import segmentar_lineas

MARGEN = 10


class MotorTrOCR(MotorHTR):
    nombre = "trocr"
    nombre_modelo = "microsoft/trocr-base-handwritten"
    _procesador = None
    _modelo = None

    def disponible(self):
        try:
            import torch  # noqa: F401
            import transformers  # noqa: F401
        except ImportError:
            return False, "falta instalar torch o transformers"
        return True, ""

    def reconocer(self, ruta):
        procesador, modelo = self._cargar_modelo()
        inicio = time.perf_counter()
        imagen = Image.open(ruta).convert("RGB")
        lineas = []
        for izquierda, arriba, derecha, abajo in segmentar_lineas(limpiar(imagen)):
            x1 = max(izquierda - MARGEN, 0)
            y1 = max(arriba - MARGEN, 0)
            x2 = min(derecha + MARGEN, imagen.width)
            y2 = min(abajo + MARGEN, imagen.height)
            recorte = imagen.crop((x1, y1, x2, y2))
            texto = self._leer(procesador, modelo, recorte)
            lineas.append(Linea(texto, izquierda, arriba))
        textos = []
        for linea in lineas:
            textos.append(linea.texto)
        texto = "\n".join(textos)
        segundos = time.perf_counter() - inicio
        return Resultado(self.nombre, texto, lineas, segundos)

    def _leer(self, procesador, modelo, recorte):
        pixeles = procesador(images=recorte, return_tensors="pt").pixel_values
        ids = modelo.generate(pixeles, max_new_tokens=64)
        return procesador.batch_decode(ids, skip_special_tokens=True)[0]

    @classmethod
    def _cargar_modelo(cls):
        if cls._modelo is None:
            from transformers import TrOCRProcessor, VisionEncoderDecoderModel

            cls._procesador = TrOCRProcessor.from_pretrained(cls.nombre_modelo)
            cls._modelo = VisionEncoderDecoderModel.from_pretrained(cls.nombre_modelo)
        return cls._procesador, cls._modelo
