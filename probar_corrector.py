import sys
from pathlib import Path

from corrector.servicio import corregir
from transcriptor import servicio


def elegir_imagen():
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path("datos/py-p2.png")


def elegir_lenguaje():
    if len(sys.argv) > 2:
        return sys.argv[2]
    return "python"


def mostrar_texto(titulo, texto):
    print(titulo)
    print("-" * 40)
    print(texto)
    print()


def mostrar_cambios(cambios):
    print(f"Lineas cambiadas por el corrector: {len(cambios)}")
    for cambio in cambios:
        print(f"Linea {cambio['linea']}:")
        print(f"  antes:   {cambio['antes'].strip()}")
        print(f"  despues: {cambio['despues'].strip()}")


def main():
    ruta = elegir_imagen()
    if not ruta.exists():
        print(f"No existe la imagen: {ruta}")
        return
    lenguaje = elegir_lenguaje()
    resultado = servicio.reconocer(ruta, "paddleocr")
    mostrar_texto("Texto reconocido", resultado.texto)
    texto, cambios = corregir(resultado, lenguaje)
    mostrar_texto("Texto corregido e indentado", texto)
    mostrar_cambios(cambios)
    print(f"Tiempo de reconocimiento: {resultado.segundos:.2f} segundos")


if __name__ == "__main__":
    main()
