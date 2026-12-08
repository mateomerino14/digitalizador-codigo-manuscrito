import statistics

from evaluador.metricas import cer
from piloto import PILOTO, normalizar, referencia_de
from transcriptor import servicio
from transcriptor.motores.paddle import MotorPaddle

IMAGENES = ["py-03", "py-06", "py-09", "py-12", "py-18"]
CONFIGURACIONES = [("medium", False), ("medium", True), ("small", True)]


def opciones(modelo, limite):
    opciones = {}
    opciones["use_doc_orientation_classify"] = False
    opciones["use_doc_unwarping"] = False
    opciones["use_textline_orientation"] = False
    opciones["enable_mkldnn"] = False
    if modelo == "small":
        opciones["text_detection_model_name"] = "PP-OCRv6_small_det"
        opciones["text_recognition_model_name"] = "PP-OCRv6_small_rec"
    if limite:
        opciones["text_det_limit_type"] = "max"
        opciones["text_det_limit_side_len"] = 960
    return opciones


def nombre_configuracion(modelo, limite):
    if limite:
        return modelo + " y limite 960"
    return modelo


def preparar_herramienta(modelo, limite):
    MotorPaddle().disponible()
    from paddleocr import PaddleOCR

    MotorPaddle._herramienta = PaddleOCR(**opciones(modelo, limite))


def medir():
    errores = []
    tiempos = []
    for imagen in IMAGENES:
        ruta = PILOTO / "python" / (imagen + ".jpg")
        resultado = servicio.reconocer(ruta, "paddleocr", False)
        error = cer(referencia_de(ruta), normalizar(resultado.texto))
        print(f"  {imagen}  cer={error:.3f}  seg={resultado.segundos:.1f}")
        errores.append(error)
        tiempos.append(resultado.segundos)
    return statistics.mean(errores), statistics.mean(tiempos)


def main():
    resumen = []
    for modelo, limite in CONFIGURACIONES:
        nombre = nombre_configuracion(modelo, limite)
        print(nombre)
        try:
            preparar_herramienta(modelo, limite)
            cer_medio, seg_medio = medir()
        except Exception as error:
            print(f"  error: {error}")
            continue
        resumen.append((nombre, cer_medio, seg_medio))
    print()
    print("configuracion            cer     seg")
    for nombre, cer_medio, seg_medio in resumen:
        print(f"{nombre:<22} {cer_medio:>6.3f} {seg_medio:>6.1f}")


if __name__ == "__main__":
    main()
