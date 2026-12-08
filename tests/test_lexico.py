from corrector.lexico import (
    corregir_texto,
    distancia_letras,
    palabra_cercana,
    separar_codigo,
)
from corrector.vocabulario import palabras_conocidas


def test_palabra_cercana():
    conocidas = palabras_conocidas("python")
    assert palabra_cercana("whlie", conocidas) == "while"
    assert palabra_cercana("pnint", conocidas) == "print"
    assert palabra_cercana("While", conocidas) == "while"


def test_palabra_lejana():
    conocidas = palabras_conocidas("python")
    assert palabra_cercana("contador", conocidas) is None
    assert palabra_cercana("x", conocidas) is None


def test_corrige_linea():
    texto, cambios = corregir_texto("whlie i < 5:\n    pnint(i)", "python")
    assert texto == "while i < 5:\n    print(i)"
    assert len(cambios) == 2
    assert cambios[0]["linea"] == 1


def test_respeta_variables():
    texto, cambios = corregir_texto("suma = 0\nsuma = suma + 1", "python")
    assert texto == "suma = 0\nsuma = suma + 1"
    assert cambios == []


def test_une_operadores():
    texto, _ = corregir_texto("if x = = 1:", "python")
    assert texto == "if x == 1:"
    texto, _ = corregir_texto("i + +;", "java")
    assert texto == "i ++;"


def test_respeta_comillas():
    texto, cambios = corregir_texto('pnint("pnint = = 1") # whlie', "python")
    assert texto == 'print("pnint = = 1") # whlie'
    assert len(cambios) == 1


def test_separar_codigo():
    partes = separar_codigo('x = "a" // fin', "java")
    assert partes == [("x = ", True), ('"a"', False), (" ", True), ("// fin", False)]


def test_distancia_letras():
    assert distancia_letras("whlie", "while") == 1
    assert distancia_letras("print", "print") == 0
    assert distancia_letras("pnint", "print") == 1


def test_variable_consistente():
    texto = "Suma = 0\nfor i in range (s):\n    soma += i\nprint (suma)"
    corregido, _ = corregir_texto(texto, "python")
    assert corregido == "suma = 0\nfor i in range(s):\n    suma += i\nprint(suma)"


def test_declaracion_java():
    texto, _ = corregir_texto("int total = 0;\ntotl = total + 1;", "java")
    assert texto == "int total = 0;\ntotal = total + 1;"


def test_variables_numeradas():
    texto = "nota1 = 5\nnota2 = 7\nprint(nota1 + nota2)"
    corregido, cambios = corregir_texto(texto, "python")
    assert corregido == texto
    assert cambios == []


def test_respeta_nombres_compuestos():
    texto = "def turn_around():\n    turn_around()\nif __name__ == '__main__':"
    corregido, cambios = corregir_texto(texto, "python")
    assert corregido == texto
    assert cambios == []


def test_respeta_docstrings():
    texto = 'def es_primo(n):\n    """\n    Returns True if n is prime\n    """'
    corregido, _ = corregir_texto(texto, "python")
    assert corregido == texto


def test_palabras_cortas():
    conocidas = palabras_conocidas("python")
    assert palabra_cercana("fon", conocidas) == "for"
    assert palabra_cercana("ben", conocidas) is None


def test_quita_espacios():
    texto, _ = corregir_texto("print (x , y [0] )\nif (x > 0) :", "python")
    assert texto == "print(x, y[0])\nif (x > 0):"


def test_une_funciones_de_python():
    texto, _ = corregir_texto("for i in range (int (n / 2)):", "python")
    assert texto == "for i in range(int(n / 2)):"


def test_separa_palabra_pegada():
    texto, _ = corregir_texto("fori in range(5):\n    print(i)", "python")
    assert texto == "for i in range(5):\n    print(i)"
    texto, _ = corregir_texto("int total = 1;\nreturntotal;", "java")
    assert texto == "int total = 1;\nreturn total;"


def test_letra_suelta_antes_de_nombre():
    texto, _ = corregir_texto("fort valor in valores:", "python")
    assert texto == "for valor in valores:"


def test_respeta_nombres_parecidos():
    texto = "notas = 5\ninput(notas)"
    corregido, cambios = corregir_texto(texto, "python")
    assert corregido == texto
    assert cambios == []


def test_linea_main_de_python():
    texto = 'def mam():\n    print(1)\nif_name —=="—mam_:\n    moim ()'
    corregido, _ = corregir_texto(texto, "python")
    esperado = 'def main():\n    print(1)\nif __name__ == "__main__":\n    main()'
    assert corregido == esperado


def test_respeta_main_bien_escrito():
    texto = "def main():\n    pass\nif __name__ == '__main__':\n    main()"
    corregido, cambios = corregir_texto(texto, "python")
    assert corregido == texto
    assert cambios == []


def test_linea_main_de_java():
    texto, _ = corregir_texto("public statc void mam(String[] arqs) {", "java")
    assert texto == "public static void main(String[] args) {"


def test_corrige_in_del_for():
    texto, _ = corregir_texto("for i m str:\n    print(i)", "python")
    assert texto == "for i in str:\n    print(i)"
    texto, _ = corregir_texto("pares = [i for i im numeros if i > 0]", "python")
    assert texto == "pares = [i for i in numeros if i > 0]"


def test_une_guiones_de_nombres():
    texto = "def es_primo(n):\n    pass\nif es-primo(7):\n    x = a-b"
    corregido, _ = corregir_texto(texto, "python")
    assert corregido == "def es_primo(n):\n    pass\nif es_primo(7):\n    x = a-b"
    texto, _ = corregir_texto("move\u2014beeper()", "python")
    assert texto == "move_beeper()"


def test_respeta_codigo_java_correcto():
    texto = "for (int d : datos) {\n    System.out.println(Arrays.toString(v));\n}"
    corregido, cambios = corregir_texto(texto, "java")
    assert corregido == texto
    assert cambios == []
