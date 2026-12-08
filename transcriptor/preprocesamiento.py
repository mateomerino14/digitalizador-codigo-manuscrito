import numpy as np
from PIL import Image, ImageFilter, ImageOps

LADO_MAXIMO = 2000
GRIS_TINTA = 110
GRIS_TINTA_AZUL = 160
DIFERENCIA_AZUL = 35
GRADOS_MINIMOS = 1.0
GANANCIA_MINIMA = 1.2
DESIGUALDAD_MINIMA = 1.2
ANCHO_MEDICION = 800
GRIS_MEDICION = 160


def orientar(imagen):
    return ImageOps.exif_transpose(imagen)


def reducir(imagen):
    lado_mayor = max(imagen.size)
    if lado_mayor <= LADO_MAXIMO:
        return imagen
    escala = LADO_MAXIMO / lado_mayor
    ancho = round(imagen.width * escala)
    alto = round(imagen.height * escala)
    return imagen.resize((ancho, alto), Image.Resampling.LANCZOS)


def _fondo(imagen):
    ancho = max(1, imagen.width // 8)
    alto = max(1, imagen.height // 8)
    pequena = imagen.resize((ancho, alto), Image.Resampling.BILINEAR)
    sin_tinta = pequena.filter(ImageFilter.MaxFilter(5))
    sin_tinta = sin_tinta.filter(ImageFilter.GaussianBlur(4))
    return sin_tinta.resize(imagen.size, Image.Resampling.BILINEAR)


def _desigualdad(base):
    gris = base.mean(axis=2)
    oscuro = max(float(np.percentile(gris, 5)), 1.0)
    return float(np.percentile(gris, 95)) / oscuro


def iluminar(imagen):
    rgb = imagen.convert("RGB")
    original = np.asarray(rgb).astype(float)
    base = np.asarray(_fondo(rgb)).astype(float)
    if _desigualdad(base) < DESIGUALDAD_MINIMA:
        return imagen
    pareja = original / np.maximum(base, 1) * 255
    return Image.fromarray(np.clip(pareja, 0, 255).astype(np.uint8))


def _contraste_filas(tinta, angulo):
    girada = tinta.rotate(angulo, resample=Image.Resampling.NEAREST, fillcolor=0)
    por_fila = np.asarray(girada).astype(float).sum(axis=1)
    return float(np.var(por_fila))


def angulo_inclinacion(imagen):
    gris = imagen.convert("L")
    if gris.width > ANCHO_MEDICION:
        escala = ANCHO_MEDICION / gris.width
        alto = max(1, round(gris.height * escala))
        gris = gris.resize((ANCHO_MEDICION, alto))
    marcas = np.where(np.asarray(gris) < GRIS_MEDICION, 255, 0)
    tinta = Image.fromarray(marcas.astype(np.uint8))
    recto = _contraste_filas(tinta, 0.0)
    mejor = 0.0
    mayor = recto
    for paso in range(-10, 11):
        angulo = paso / 2
        valor = _contraste_filas(tinta, angulo)
        if valor > mayor:
            mayor = valor
            mejor = angulo
    if abs(mejor) < GRADOS_MINIMOS or mayor < recto * GANANCIA_MINIMA:
        return 0.0
    return mejor


def enderezar(imagen):
    angulo = angulo_inclinacion(imagen)
    if angulo == 0:
        return imagen
    rgb = imagen.convert("RGB")
    metodo = Image.Resampling.BICUBIC
    return rgb.rotate(angulo, resample=metodo, expand=True, fillcolor="white")


def limpiar(imagen):
    rgb = np.asarray(imagen.convert("RGB")).astype(int)
    gris = np.asarray(imagen.convert("L")).astype(int)
    rojo = rgb[:, :, 0]
    azul = rgb[:, :, 2]
    oscuro = gris < GRIS_TINTA
    tinta_azul = (azul - rojo > DIFERENCIA_AZUL) & (gris < GRIS_TINTA_AZUL)
    tinta = oscuro | tinta_azul
    limpia = np.where(tinta, 0, 255).astype(np.uint8)
    return Image.fromarray(limpia).filter(ImageFilter.MedianFilter(3))
