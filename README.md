# 📦 Cajas

> version web de la clase Cajas CLI.

`Cajas` transforma una lista anidada en un índice de acceso rápido. A partir de una estructura formada por listas y claves como `c:0` o `f:A`, la aplicación calcula la posición de cada elemento, permite consultar y actualizar sus valores y muestra los resultados en una interfaz interactiva de terminal.

## ✨ Funcionalidades

- Recorre listas anidadas de cualquier profundidad.
- Convierte la estructura en una lista plana de claves.
- Relaciona cada clave con su ruta dentro de la estructura.
- Consulta valores por clave.
- Actualiza valores sin modificar la estructura original.
- Valida claves duplicadas y prefijos no permitidos.
- Calcula niveles, posiciones y coordenadas de cada elemento.
- Presenta los datos en tablas alineadas en la terminal.
- Incluye un menú jerárquico para ejecutar las operaciones principales.

## 🛠️ Requisitos

- Python **3.12 o superior**.
- Una terminal compatible con Python. La aplicación está orientada principalmente a Windows.

No es necesario instalar paquetes de terceros: el proyecto utiliza solamente módulos de la biblioteca estándar de Python.

Comprueba tu versión con:

```powershell
python --version
```

## 🚀 Ejecución rápida

Abre PowerShell en la carpeta del proyecto y ejecuta:

```powershell
python over_main_Cajas.py
```

Se mostrará un menú parecido al siguiente:

```text
a. Base Recursiva
    a.1. Ver Base Recursiva
b. Sobre Valores
    b.1. Inicia Values
    b.2. obtener Value
    b.3. Obtener Datos Recursivos
    b.4. Actualiza Valor
c. Impresion
    c.1. PrinteX
```

Escribe la ruta de la opción, por ejemplo `b.2`, y pulsa `Enter`. Los comandos especiales del menú son:

| Comando | Acción |
| :---: | --- |
| `<<<` | Salir |
| `?` | Mostrar ayuda |
| `<` | Repetir el menú |

## 🧩 Modelo de datos

La estructura de entrada es una lista que puede contener otras listas. Sus elementos finales deben ser claves únicas con el formato `prefijo:identificador`.

```python
lista_estructura = [
    [["c:0", "c:x"], [["f:3", "f:A"], "c:4"], ["f:5", "f:9"]],
    ["c:1", "c:6", "c:M"],
    ["c:2", "c:7", "c:8"],
]
```

Los prefijos admitidos inicialmente son:

| Prefijo | Uso conceptual |
| :---: | --- |
| `c` | Caja o columna |
| `f` | Fila |

El identificador situado después de `:` puede ser numérico o alfanumérico. Todas las claves deben ser únicas.

La clase conserva dos estructuras separadas:

- `listaEstructura`: dibujo original y referencia de las posiciones.
- `listaValues`: copia profunda donde se almacenan los valores actuales.

De esta forma, una clave continúa identificando la misma posición aunque su valor sea reemplazado.

## 💻 Uso como módulo

La clase principal también se puede utilizar sin abrir el menú:

```python
from sobreForms.classCajasDraw import CajasDraw


estructura = [
    ["c:0", ["f:1", "f:2"]],
    ["c:3"],
]

cajas = CajasDraw(listaEstructura=estructura)

# Busca la ruta exacta de una clave dentro de la lista anidada.
print(cajas.getPosicion_ByObj("f:2"))
# [0, 1, 1]

# Al comenzar, el valor coincide con la clave de la estructura.
print(cajas.getValue("f:2"))
# f:2

# El valor cambia en listaValues, pero la estructura original se conserva.
cajas.updtVal("f:2", 42)
print(cajas.getValue("f:2"))
# 42
```

### Inicializar todos los valores

```python
cajas.iniValues()

print(cajas.getValue("c:0"))
# None
```

### Obtener el índice completo

```python
datos = cajas.getData_RCSV(cajas.listaEstructura)

for elemento in datos:
    print(elemento)
```

Cada registro tiene esta forma:

```text
{
    "clave": [
        nivel,
        contador_del_recorrido,
        ruta_completa,
        primera_coordenada,
        segunda_coordenada,
        penultima_coordenada,
        ultima_coordenada,
        valor_actual
    ]
}
```

Para mostrar estos registros como una tabla alineada:

```python
cajas.imprDiccDATA()
```

## 📖 API principal

| Método | Descripción | Retorno |
| --- | --- | --- |
| `getPosicion_ByObj(clave)` | Busca la ruta de índices de una clave. | `list[int]` o `None` |
| `getValue(clave)` | Obtiene el valor actual asociado. | Cualquier valor o `None` |
| `updtVal(clave, valor)` | Actualiza el valor asociado a una clave. | `True` o `False` |
| `iniValues()` | Inicializa todos los valores a `None`. | `None` |
| `get_VALStrcTK(byCopy=True)` | Devuelve los valores; por defecto, como copia profunda. | `list` |
| `getFila(indice)` | Devuelve una fila de primer nivel. | Elemento o `None` |
| `getListaPlana_ByEstructura(lista)` | Aplana una estructura anidada. | `list` |
| `getData_RCSV(item)` | Genera los metadatos del recorrido recursivo. | `list[dict]` |
| `BaseRCSV(item)` | Imprime el recorrido, nivel y posición. | `None` |
| `imprDiccDATA()` | Imprime los metadatos en formato tabular. | `None` |
| `set_lst_valid_char(prefijo)` | Añade un prefijo permitido. | `list` o `None` |

## 🗂️ Estructura del proyecto

```text
Cajas/
├── over_main_Cajas.py
├── classXindeX.py
├── sobreForms/
│   ├── __init__.py
│   └── classCajasDraw.py
└── README.md
```

- **`over_main_Cajas.py`**: punto de entrada, estructura de ejemplo y conexión entre el menú y las operaciones.
- **`classXindeX.py`**: sistema de menús jerárquicos para la terminal.
- **`sobreForms/classCajasDraw.py`**: lógica de estructuras, recorridos, validaciones, valores y tablas de salida.
- **`sobreForms/__init__.py`**: declara `sobreForms` como paquete de Python.

## ⚙️ Personalización

Para usar otra disposición en el programa interactivo, modifica `listaEstructura` en `over_main_Cajas.py`:

```python
listaEstructura = [
    ["c:0", "c:1", "c:2"],
    ["c:3", ["f:4", "f:5"]],
]
```

Los prefijos permitidos se encuentran en `self.lst_valid_char`, dentro de `CajasDraw`. Si necesitas admitir otro, añádelo a esa configuración antes de crear una estructura que lo utilice.

## 🌱 A partir de aquí

Los siguientes ejemplos no son funcionalidades adicionales ya incluidas en el proyecto. Son tres usos concretos que se pueden construir con la clase actual porque `CajasDraw` permite representar posiciones anidadas, localizar cada clave y asociarle un valor modificable.

### 1. Inventario de un almacén

Una lista anidada puede representar zonas, estanterías y huecos de un almacén. La clave identifica una ubicación física y `listaValues` guarda el producto que contiene en ese momento.

```python
from sobreForms.classCajasDraw import CajasDraw


almacen = [
    ["c:A-01", ["f:A-01-1", "f:A-01-2"]],
    ["c:B-01", ["f:B-01-1", "f:B-01-2"]],
]

inventario = CajasDraw(almacen)

# Registra el contenido de dos huecos del almacén.
inventario.updtVal("f:A-01-1", {"producto": "Tornillos", "cantidad": 250})
inventario.updtVal("f:B-01-2", {"producto": "Tuercas", "cantidad": 120})

# Consulta el contenido usando la clave de la ubicación.
print(inventario.getValue("f:A-01-1"))
# {'producto': 'Tornillos', 'cantidad': 250}

# Obtiene la ruta interna del hueco dentro de la estructura.
print(inventario.getPosicion_ByObj("f:B-01-2"))
# [1, 1, 1]
```

Este uso resulta útil cuando la distribución del almacén es fija, pero el contenido de cada hueco cambia. La estructura conserva las ubicaciones y los valores almacenan las existencias actuales. Para convertirlo en una aplicación completa todavía habría que añadir persistencia en un archivo o base de datos.

### 2. Estado de un formulario o una cuadrícula

Las claves también pueden identificar campos agrupados por secciones. Cada campo mantiene su posición, mientras que su respuesta se actualiza de forma independiente.

```python
from sobreForms.classCajasDraw import CajasDraw


formulario = [
    ["c:datos-personales", ["f:nombre", "f:correo"]],
    ["c:preferencias", ["f:idioma", "f:notificaciones"]],
]

respuestas = CajasDraw(formulario)
respuestas.iniValues()

# Guarda las respuestas sin alterar el dibujo del formulario.
respuestas.updtVal("f:nombre", "Ana")
respuestas.updtVal("f:correo", "ana@example.com")
respuestas.updtVal("f:idioma", "es")
respuestas.updtVal("f:notificaciones", True)

print(respuestas.getValue("f:idioma"))
# es

print(respuestas.get_VALStrcTK())
# [[None, ['Ana', 'ana@example.com']], [None, ['es', True]]]
```

La separación entre `listaEstructura` y `listaValues` permite conservar el esquema del formulario y trabajar con sus respuestas. Sobre esta base se podrían añadir validaciones por campo, una interfaz gráfica o la exportación de resultados.

### 3. Seguimiento de una lista de comprobación

Una estructura jerárquica puede agrupar comprobaciones por fases. El valor de cada tarea puede ser un diccionario con su estado, responsable u observaciones.

```python
from sobreForms.classCajasDraw import CajasDraw


plan_pruebas = [
    ["c:instalacion", ["f:dependencias", "f:configuracion"]],
    ["c:ejecucion", ["f:prueba-unitaria", "f:prueba-manual"]],
]

seguimiento = CajasDraw(plan_pruebas)
seguimiento.iniValues()

# Actualiza el estado de cada comprobación por su clave.
seguimiento.updtVal(
    "f:dependencias",
    {"estado": "completada", "responsable": "Ana"},
)
seguimiento.updtVal(
    "f:prueba-manual",
    {"estado": "pendiente", "responsable": "Luis"},
)

print(seguimiento.getValue("f:prueba-manual"))
# {'estado': 'pendiente', 'responsable': 'Luis'}

# Muestra en terminal las claves, posiciones y valores actuales.
seguimiento.imprDiccDATA()
```

Este modelo permite consultar una comprobación concreta o imprimir una vista general con `imprDiccDATA()`. Para usarlo entre distintas ejecuciones sería necesario guardar y recuperar `listaValues`.

## ✅ Validación y comprobaciones

Puedes comprobar la sintaxis de todo el proyecto con:

```powershell
python -m compileall -q over_main_Cajas.py classXindeX.py sobreForms
```

Durante la creación de `CajasDraw`, la aplicación rechaza:

- claves duplicadas;
- claves cuyo prefijo no sea `c` o `f`;
- elementos que no respeten el formato esperado por la validación.

Cuando la estructura es válida, la terminal muestra:

```text
Estructura Registrada :)
```

## ⚠️ Consideraciones actuales

- Los cambios se mantienen en memoria: al cerrar el programa no se guardan en un archivo o base de datos.
- La aplicación proporciona una interfaz de terminal, no una interfaz gráfica.
- `Familia`, incluida en `classCajasDraw.py`, es una ampliación en desarrollo y varios de sus métodos todavía no están implementados.
- Para finalizar el menú debe utilizarse `<<<`; `Ctrl+C` también interrumpe el proceso desde la terminal.

---

Hecho con Python y recursividad para explorar estructuras complejas de una forma sencilla.
