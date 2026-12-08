# RA5: Calculadora Geométrica

## 1. Crear y activar el entorno virtual

Para crear el entorno virtual, nos situamos en la carpeta principal del
proyecto y ejecutamos:

``` shell
python -m venv .venv
```

### Activación del entorno virtual

**Windows (PowerShell):**

``` powershell
.\.venv\Scripts\Activate.ps1
```

**Linux/macOS:**

``` shell
source .venv/bin/activate
```

## 2. Instalar dependencias

Con el entorno virtual activado, ejecutamos:

``` shell
python -m pip install -r requirements.txt
```

## 3. Ejecutar la calculadora

Desde la carpeta principal del proyecto, ejecutamos:

``` shell
python principal.py
```

## 4. Ejecutar las pruebas

Para ejecutar todas las pruebas del proyecto:

``` shell
python -m pytest -v
```

También podemos ejecutar las pruebas por separado.

**Funciones geométricas:**

``` shell
python -m pytest tests/test_areas_geometricas.py -v
```

**Programa principal:**

``` shell
python -m pytest tests/test_principal.py -v
```

## 5. Errores que gestiona el programa

La calculadora incorpora validaciones y gestión de excepciones para
evitar cálculos incorrectos y permitir que el usuario continúe
utilizando el programa después de introducir datos no válidos.

Se gestionan las siguientes situaciones:

| Entrada | Operación | Comportamiento esperado | Excepción |
|---------|-----------|-------------------------|-----------|
| `b=5, a=3` | Rectángulo | Devuelve `15.00` | Ninguna |
| `b=5, a=-3` | Rectángulo | Muestra un mensaje de error | `ValueError` |
| `b=5, a=0` | Rectángulo | Muestra un mensaje de error | `ValueError` |
| `b=5, a="abc"` | Rectángulo | Dato no numérico | `TypeError` |
| `r=5` | Círculo | Devuelve `78.54` | Ninguna |
| `r=0` | Círculo | Muestra un mensaje de error | `ValueError` |
| `r=-2` | Círculo | Muestra un mensaje de error | `ValueError` |
| `r="abc"` | Círculo | Muestra un mensaje de error | `TypeError` |
| `l=3` | Cuadrado | Devuelve `9.00` | Ninguna |
| `l=-2` | Cuadrado | Muestra un mensaje de error | `ValueError` |
| `l=0` | Cuadrado | Muestra un mensaje de error | `ValueError` |
| `l="abc"` | Cuadrado | Dato no numérico | `TypeError` |
| `opción="hola"` | Menú | Debe introducirse un entero | `ValueError` |

Las funciones geométricas comprueban el tipo de dato recibido.
Si reciben una medida que no sea numérica (`int` o `float`), lanzan una
excepción `TypeError`.