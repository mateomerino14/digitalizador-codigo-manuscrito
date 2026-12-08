from app.resaltado import html_corregido, lineas_dudosas, partes_cambiadas
from comun.resultados import Linea


def test_marca_palabra_cambiada():
    partes = partes_cambiadas("whlie i < 5:", "while i < 5:")
    assert partes == [("while", True), (" i < 5:", False)]


def test_linea_sin_cambios():
    partes = partes_cambiadas("x = 1", "x = 1")
    assert partes == [("x = 1", False)]


def test_marca_espacio_quitado():
    partes = partes_cambiadas("print (x)", "print(x)")
    assert partes == [("print", False), ("(", True), ("x)", False)]


def test_lineas_dudosas():
    lineas = [Linea("x = 1", 0, 0, 95.0), Linea("pnint(x)", 0, 30, 60.0)]
    lineas.append(Linea("y = 2", 0, 60))
    assert lineas_dudosas(lineas) == {2}


def test_html_escapa_simbolos():
    lineas = [Linea("if a < b:", 0, 0, 90.0)]
    html = html_corregido("if a < b:", [], lineas)
    assert "a &lt; b" in html
    assert '<span class="cambio">' not in html


def test_html_resalta_cambio():
    lineas = [Linea("pnint(x)", 0, 0, 50.0)]
    cambios = [{"linea": 1, "antes": "pnint(x)", "despues": "print(x)"}]
    html = html_corregido("print(x)", cambios, lineas)
    assert '<span class="cambio">print</span>' in html
    assert 'class="baja"' in html
