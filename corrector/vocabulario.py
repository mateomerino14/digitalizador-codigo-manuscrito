RESERVADAS_PYTHON = """
False None True and as assert async await break class continue def
del elif else except finally for from global if import in is lambda
nonlocal not or pass raise return try while with yield
"""

RESERVADAS_JAVA = """
abstract assert boolean break byte case catch char class const
continue default do double else enum extends final finally float for
goto if implements import instanceof int interface long native new
package private protected public return short static strictfp super
switch synchronized this throw throws transient try void volatile
while true false null
"""

FUNCIONES_PYTHON = """
print input int float str bool len range list dict abs max min sum
round sorted enumerate append split main
"""

FUNCIONES_JAVA = """
String System out println print printf Scanner in nextInt nextDouble
nextLine next close main args Math Integer parseInt length charAt
equals ArrayList add get size toString
"""

OPERADORES_PYTHON = "+ - * / // % ** = == != < > <= >= += -= *= /= //= %= **="
OPERADORES_JAVA = "+ - * / % = == != < > <= >= += -= *= /= %= ++ -- && || !"

SIMBOLOS_PYTHON = "( ) [ ] { } : , . ' \" #"
SIMBOLOS_JAVA = "( ) [ ] { } ; , . ' \""


def _por_lenguaje(python, java):
    return {"python": set(python.split()), "java": set(java.split())}


PALABRAS_RESERVADAS = _por_lenguaje(RESERVADAS_PYTHON, RESERVADAS_JAVA)
FUNCIONES_COMUNES = _por_lenguaje(FUNCIONES_PYTHON, FUNCIONES_JAVA)
OPERADORES = _por_lenguaje(OPERADORES_PYTHON, OPERADORES_JAVA)
SIMBOLOS = _por_lenguaje(SIMBOLOS_PYTHON, SIMBOLOS_JAVA)


def palabras_conocidas(lenguaje):
    if lenguaje not in PALABRAS_RESERVADAS:
        raise ValueError("lenguaje no soportado")
    return PALABRAS_RESERVADAS[lenguaje] | FUNCIONES_COMUNES[lenguaje]
