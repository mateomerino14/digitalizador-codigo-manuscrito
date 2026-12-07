# Vocabulario de cada lenguaje para la correccion lexica

PALABRAS_RESERVADAS = {
    "python": set(
        """
        False None True and as assert async await break class continue def
        del elif else except finally for from global if import in is lambda
        nonlocal not or pass raise return try while with yield
        """.split()
    ),
    "java": set(
        """
        abstract assert boolean break byte case catch char class const
        continue default do double else enum extends final finally float for
        goto if implements import instanceof int interface long native new
        package private protected public return short static strictfp super
        switch synchronized this throw throws transient try void volatile
        while true false null
        """.split()
    ),
}

FUNCIONES_COMUNES = {
    "python": set(
        """
        print input int float str bool len range list dict abs max min sum
        round sorted enumerate append split main
        """.split()
    ),
    "java": set(
        """
        String System out println print printf Scanner in nextInt nextDouble
        nextLine next close main args Math Integer parseInt length charAt
        equals ArrayList add get size
        """.split()
    ),
}

OPERADORES = {
    "python": set(
        """
        + - * / // % ** = == != < > <= >= += -= *= /= //= %= **=
        """.split()
    ),
    "java": set(
        """
        + - * / % = == != < > <= >= += -= *= /= %= ++ -- && || !
        """.split()
    ),
}

SIMBOLOS = {
    "python": set("( ) [ ] { } : , . ' \" #".split()),
    "java": set("( ) [ ] { } ; , . ' \"".split()),
}


# Palabras contra las que se compara cada palabra reconocida
def palabras_conocidas(lenguaje):
    if lenguaje not in PALABRAS_RESERVADAS:
        raise ValueError("lenguaje no soportado")
    return PALABRAS_RESERVADAS[lenguaje] | FUNCIONES_COMUNES[lenguaje]