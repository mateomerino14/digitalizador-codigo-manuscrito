from comun.resultados import Linea, Resultado
from corrector.indentacion import indentar, niveles
from corrector.servicio import corregir


def test_niveles_python():
    lineas = [
        Linea("for i in range(3):", 40, 10),
        Linea("if i > 0:", 95, 60),
        Linea("print(i)", 150, 110),
        Linea("print('fin')", 42, 160),
    ]
    assert niveles(lineas, "python") == [0, 1, 2, 0]


def test_bloque_sin_desplazar():
    lineas = [Linea("while x:", 40, 10), Linea("x = x - 1", 45, 60)]
    assert niveles(lineas, "python") == [0, 1]


def test_cierre_java():
    lineas = [
        Linea("if (x > 0) {", 40, 10),
        Linea("x--;", 90, 60),
        Linea("}", 90, 110),
    ]
    assert indentar(lineas, "java") == "if (x > 0) {\n    x--;\n}"


def test_sin_lineas():
    assert niveles([], "python") == []


def test_corregir_resultado():
    lineas = [Linea("whlie x:", 40, 10), Linea("pnint(x)", 95, 60)]
    resultado = Resultado("prueba", "whlie x:\npnint(x)", lineas)
    texto, cambios = corregir(resultado, "Python")
    assert texto == "while x:\n    print(x)"
    assert len(cambios) == 2
