import tempfile
from pathlib import Path

from PIL import Image

from transcriptor import preprocesamiento
from transcriptor.motores import MOTORES


def motores_disponibles():
    estado = {}
    for nombre, clase in MOTORES.items():
        listo, motivo = clase().disponible()
        if listo:
            estado[nombre] = "listo"
        else:
            estado[nombre] = motivo
    return estado


def _preparar(imagen):
    imagen = preprocesamiento.orientar(imagen)
    imagen = preprocesamiento.reducir(imagen)
    imagen = preprocesamiento.iluminar(imagen)
    return preprocesamiento.enderezar(imagen)


def reconocer(ruta, nombre_motor, limpiar_imagen=True, avisar=None):
    if nombre_motor not in MOTORES:
        raise ValueError(f"motor desconocido: {nombre_motor}")
    ruta = Path(ruta)
    if not ruta.exists():
        raise FileNotFoundError(f"no existe la imagen: {ruta}")
    motor = MOTORES[nombre_motor]()
    listo, motivo = motor.disponible()
    if not listo:
        raise RuntimeError(f"{nombre_motor} no disponible: {motivo}")
    _avisar(avisar, "Orientando, iluminando y enderezando la imagen")
    imagen = _preparar(Image.open(ruta))
    if limpiar_imagen:
        _avisar(avisar, "Limpiando la cuadrícula del papel")
        imagen = preprocesamiento.limpiar(imagen)
    _avisar(avisar, "Reconociendo el texto")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as carpeta:
        preparada = Path(carpeta) / "preparada.png"
        imagen.save(preparada)
        return motor.reconocer(preparada)


def _avisar(avisar, mensaje):
    if avisar is not None:
        avisar(mensaje)
