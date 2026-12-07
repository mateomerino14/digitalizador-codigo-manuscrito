from PIL import Image, ImageDraw

from transcriptor.preprocesamiento import (
    angulo_inclinacion,
    enderezar,
    iluminar,
    limpiar,
    orientar,
    reducir,
)


def hoja(color, ancho=1):
    imagen = Image.new("RGB", (40, 40), "white")
    ImageDraw.Draw(imagen).line([(0, 20), (39, 20)], fill=color, width=ancho)
    return imagen


def test_quita_cuadricula():
    limpia = limpiar(hoja((150, 180, 220)))
    assert limpia.getpixel((20, 20)) == 255


def test_tinta_negra():
    limpia = limpiar(hoja((30, 30, 30), ancho=5))
    assert limpia.getpixel((20, 20)) == 0


def test_tinta_azul():
    limpia = limpiar(hoja((90, 110, 180), ancho=5))
    assert limpia.getpixel((20, 20)) == 0


def test_quita_puntos():
    imagen = Image.new("RGB", (40, 40), "white")
    imagen.putpixel((20, 20), (0, 0, 0))
    assert limpiar(imagen).getpixel((20, 20)) == 255


def test_reduce_grande():
    imagen = Image.new("RGB", (4000, 3000), "white")
    assert reducir(imagen).size == (2000, 1500)


def test_deja_pequena():
    imagen = Image.new("RGB", (800, 600), "white")
    assert reducir(imagen).size == (800, 600)


def test_endereza_foto():
    imagen = Image.new("RGB", (60, 40), "white")
    datos = imagen.getexif()
    datos[274] = 6
    imagen.info["exif"] = datos.tobytes()
    assert orientar(imagen).size == (40, 60)


def hoja_con_sombra():
    imagen = Image.new("RGB", (800, 400), "white")
    dibujo = ImageDraw.Draw(imagen)
    for x in range(800):
        gris = 110 + x * 140 // 800
        dibujo.line([(x, 0), (x, 399)], fill=(gris, gris, gris))
    dibujo.line([(80, 200), (720, 200)], fill=(20, 20, 20), width=4)
    return imagen


def test_ilumina_fondo_parejo():
    pareja = iluminar(hoja_con_sombra()).convert("L")
    assert pareja.getpixel((40, 80)) > 220
    assert pareja.getpixel((760, 80)) > 220


def test_ilumina_conserva_tinta():
    pareja = iluminar(hoja_con_sombra()).convert("L")
    assert pareja.getpixel((400, 200)) < 110


def hoja_con_lineas():
    imagen = Image.new("RGB", (400, 300), "white")
    dibujo = ImageDraw.Draw(imagen)
    for y in range(60, 260, 40):
        dibujo.line([(40, y), (360, y)], fill=(0, 0, 0), width=6)
    return imagen


def test_detecta_inclinacion():
    girada = hoja_con_lineas().rotate(4, expand=True, fillcolor="white")
    assert abs(angulo_inclinacion(girada) + 4) <= 0.5


def test_deja_hoja_derecha():
    imagen = hoja_con_lineas()
    assert enderezar(imagen) is imagen


def test_deja_luz_pareja():
    imagen = Image.new("RGB", (800, 400), (235, 235, 235))
    assert iluminar(imagen) is imagen
