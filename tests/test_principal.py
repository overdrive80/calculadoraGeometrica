import math
from principal import main


################# ENTRADAS DE MENU ######################
# Monkeypatch sirve para simular entrada de usuario
# Capsys: captura la salida de consola (stdout/stderr)
def test_opcion_menu_no_entero(monkeypatch, capsys):

    # 1. Creamos un iterador con las entradas del usuario.
    # Siempre termina con "0" para salir del programa
    teclas_pulsadas = iter(["hola", "0"])

    # 2. Sustituimos temporalmente la función input() por una función
    # lambda que devuelve los valores del iterador, uno a uno.
    # Los valores devueltos por input() serán los que definimos en teclas_pulsadas.
    monkeypatch.setattr("builtins.input", lambda _: next(teclas_pulsadas))

    # 3. Iniciar programa
    main()

    # 4. Leer la salida del programa (stdout)
    salida = capsys.readouterr().out

    # 5. Verificar aserción
    assert "Error: debes introducir un número entero." in salida


# Rango valido [0,1,2,3]
def test_opcion_menu_fuera_rango(monkeypatch, capsys):

    teclas_pulsadas = iter(["5", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(teclas_pulsadas))

    main()

    salida = capsys.readouterr().out

    assert "Opción no reconocida. Selecciona 0, 1, 2 o 3." in salida


################# ENTRADAS DE DIMENSIONES NEGATIVAS ######################
def test_rectangulo_dimension_negativa_parametro1(monkeypatch, capsys):

    teclas_pulsadas = iter(["1", "-5", "1", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(teclas_pulsadas))

    main()

    salida = capsys.readouterr().out

    assert "Error: la base debe ser mayor que cero." in salida


def test_rectangulo_dimension_negativa_parametro2(monkeypatch, capsys):

    teclas_pulsadas = iter(["1", "5", "-5", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(teclas_pulsadas))

    main()

    salida = capsys.readouterr().out

    assert "Error: la altura debe ser mayor que cero." in salida


def test_cuadrado_dimension_negativa(monkeypatch, capsys):

    teclas_pulsadas = iter(["2", "-5", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(teclas_pulsadas))

    main()

    salida = capsys.readouterr().out

    assert "Error: el lado debe ser mayor que cero." in salida


def test_circulo_dimension_negativa(monkeypatch, capsys):

    teclas_pulsadas = iter(["3", "-5", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(teclas_pulsadas))

    main()

    salida = capsys.readouterr().out

    assert "Error: el radio debe ser mayor que cero." in salida


################# ENTRADAS DE DIMENSIONES CERO ######################
def test_rectangulo_dimension_cero_parametro1(monkeypatch, capsys):

    teclas_pulsadas = iter(["1", "0", "1", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(teclas_pulsadas))

    main()

    salida = capsys.readouterr().out

    assert "Error: la base debe ser mayor que cero." in salida


def test_rectangulo_dimension_cero_parametro2(monkeypatch, capsys):

    teclas_pulsadas = iter(["1", "5", "0", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(teclas_pulsadas))

    main()

    salida = capsys.readouterr().out

    assert "Error: la altura debe ser mayor que cero." in salida


def test_cuadrado_dimension_cero(monkeypatch, capsys):

    teclas_pulsadas = iter(["2", "0", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(teclas_pulsadas))

    main()

    salida = capsys.readouterr().out

    assert "Error: el lado debe ser mayor que cero." in salida


def test_circulo_dimension_cero(monkeypatch, capsys):

    teclas_pulsadas = iter(["3", "0", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(teclas_pulsadas))

    main()

    salida = capsys.readouterr().out

    assert "Error: el radio debe ser mayor que cero." in salida


################# ENTRADAS DE TIPO INCORRECTO ######################
def test_rectangulo_tipo_incorrecto_parametro1(monkeypatch, capsys):

    teclas_pulsadas = iter(["1", "abc", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(teclas_pulsadas))

    main()

    salida = capsys.readouterr().out

    assert "Error: debes introducir valores numéricos." in salida


def test_rectangulo_tipo_incorrecto_parametro2(monkeypatch, capsys):

    teclas_pulsadas = iter(["1", "5", "abc", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(teclas_pulsadas))

    main()

    salida = capsys.readouterr().out

    assert "Error: debes introducir valores numéricos." in salida


def test_cuadrado_tipo_incorrecto(monkeypatch, capsys):

    teclas_pulsadas = iter(["2", "abc", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(teclas_pulsadas))

    main()

    salida = capsys.readouterr().out

    assert "Error: debes introducir valores numéricos." in salida


def test_circulo_tipo_incorrecto(monkeypatch, capsys):

    teclas_pulsadas = iter(["3", "abc", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(teclas_pulsadas))

    main()

    salida = capsys.readouterr().out

    assert "Error: debes introducir valores numéricos." in salida


################# ENTRADAS CORRECTAS ######################
def test_rectangulo_correcto(monkeypatch, capsys):

    teclas_pulsadas = iter(["1", "5", "3", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(teclas_pulsadas))

    main()

    salida = capsys.readouterr().out

    resultado = 5 * 3
    assert f"El área del rectángulo es: {resultado:.2f}" in salida


def test_cuadrado_correcto(monkeypatch, capsys):

    teclas_pulsadas = iter(["2", "5", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(teclas_pulsadas))

    main()

    salida = capsys.readouterr().out

    resultado = 5**2
    assert f"El área del cuadrado es: {resultado:.2f}" in salida


def test_circulo_correcto(monkeypatch, capsys):

    teclas_pulsadas = iter(["3", "5", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(teclas_pulsadas))

    main()

    salida = capsys.readouterr().out

    resultado = math.pi * 5**2
    assert f"El área del círculo es: {resultado:.2f}" in salida
