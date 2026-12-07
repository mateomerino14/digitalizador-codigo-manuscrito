import keyword

import pytest

from corrector.vocabulario import (
    FUNCIONES_COMUNES,
    PALABRAS_RESERVADAS,
    palabras_conocidas,
)


def test_reservadas_python():
    assert PALABRAS_RESERVADAS["python"] == set(keyword.kwlist)


def test_reservadas_java():
    assert {"while", "int", "public", "static"} <= PALABRAS_RESERVADAS["java"]


def test_funciones_separadas():
    for lenguaje in ["python", "java"]:
        comunes = FUNCIONES_COMUNES[lenguaje] & PALABRAS_RESERVADAS[lenguaje]
        assert comunes == set()


def test_palabras_conocidas():
    palabras = palabras_conocidas("python")
    assert "while" in palabras
    assert "print" in palabras


def test_lenguaje_no_soportado():
    with pytest.raises(ValueError):
        palabras_conocidas("c++")
