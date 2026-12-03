import copy
import os
from pprint import pprint

from classXindeX import XindeX
from sobreForms.classCajasDraw import CajasDraw


# eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee
# Estructura usada en todas las opciones y pruebas de este programa.
LISTA_ESTRUCTURA_EJEMPLO = [
    [["c:0", "c:x"], [["f:3", "f:A"], "c:4"], ["f:5", "f:9"]],
    ["c:1", "c:6", "c:M"],
    ["c:2", "c:7", "c:8"],
]


# iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii
# Objeto principal. listaValues empieza siendo una copia de la estructura.
CAJAS = CajasDraw(listaEstructura=LISTA_ESTRUCTURA_EJEMPLO)


# -------------------------------------------------------------------------
# Pequeñas ayudas para no repetir validaciones en las opciones interactivas.
def pedir_clave(mensaje="Intro keyStrucTK: "):
    clave = input(mensaje).strip()
    if clave not in CAJAS.listaKeys:
        print(f"La clave '{clave}' no existe.")
        return None
    return clave


def pedir_indice(limite, mensaje="Intro indice: "):
    texto = input(mensaje).strip()
    try:
        indice = int(texto)
    except ValueError:
        print(f"'{texto}' no es un indice numerico.")
        return None

    if not 0 <= indice < limite:
        print(f"Indice fuera de rango. Usa un valor entre 0 y {limite - 1}.")
        return None
    return indice


# =========================================================================
# 1. CONOCER LA ESTRUCTURA
def ver_estructura_ejemplo():
    print("\nESTRUCTURA DE EJEMPLO")
    pprint(CAJAS.listaEstructura, width=100, sort_dicts=False)


def ver_resumen_estructura():
    print("\nRESUMEN DE LA ESTRUCTURA")
    print(f"Filas de primer nivel : {CAJAS.numFilas}")
    print(f"Listas internas       : {CAJAS.numListasInternas}")
    print(f"Numero de claves      : {len(CAJAS.listaKeys)}")
    print(f"Prefijos validos      : {CAJAS.get_lst_valid_char()}")


def ver_claves_planas():
    print("\nCLAVES EN ORDEN DE RECORRIDO")
    for indice, clave in enumerate(CAJAS.listaKeys):
        print(f"[{indice:02}] {clave}")


def ver_indice_clave_posicion():
    print("\nINDICE COMPLETO: CLAVE -> POSICION")
    for clave, posicion in CAJAS.dictEstructura.items():
        print(f"{clave:<6} -> {posicion}")


def ver_valores_actuales():
    print("\nLISTA DE VALORES ACTUALES")
    pprint(CAJAS.get_VALStrcTK(), width=100, sort_dicts=False)


def ver_estado_completo():
    print(CAJAS)


# =========================================================================
# 2. CONSULTAR LA ESTRUCTURA
def obtener_fila():
    indice = pedir_indice(CAJAS.numFilas, "Intro indice de fila: ")
    if indice is not None:
        print(f"Fila {indice}: {CAJAS.getFila(indice)}")


def buscar_posicion():
    clave = pedir_clave("Intro clave para buscar su posicion: ")
    if clave:
        print(f"Posicion de {clave}: {CAJAS.getPosicion_ByObj(clave)}")


def obtener_item_por_posicion():
    print("Escribe una ruta separada por puntos. Ejemplo: 0.1.0.1")
    texto = input("Intro posicion: ").strip()
    try:
        posicion = [int(indice) for indice in texto.split(".")]
    except ValueError:
        print("Posicion no valida. Usa solamente numeros y puntos.")
        return

    item = CAJAS.getItem_ByPosicion(CAJAS.listaEstructura, posicion)
    print(f"Item en {posicion}: {item}")


def obtener_valor_por_clave():
    clave = pedir_clave("Intro clave para obtener su valor: ")
    if clave:
        print(f"Valor de {clave}: {CAJAS.getValue(clave)}")


def obtener_valor_por_indice():
    indice = pedir_indice(len(CAJAS.listaKeys), "Intro indice de la clave: ")
    if indice is not None:
        clave = CAJAS.listaKeys[indice]
        print(f"Indice {indice} -> {clave} -> {CAJAS.getValue(clave)}")


# =========================================================================
# 3. MODIFICAR LOS VALORES
def actualizar_valor():
    clave = pedir_clave("Intro clave que quieres actualizar: ")
    if not clave:
        return

    nuevo_valor = input("Intro nuevo valor: ")
    if CAJAS.updtVal(clave, nuevo_valor):
        print(f"Valor actualizado. {clave} -> {CAJAS.getValue(clave)}")
    else:
        print(f"No se pudo actualizar {clave}.")


def iniciar_valores_caja():
    CAJAS.iniValues()
    print("Todos los valores han sido inicializados a None.")


def restaurar_valores_originales():
    CAJAS.listaValues = copy.deepcopy(CAJAS.listaEstructura)
    print("Los valores vuelven a coincidir con la estructura de ejemplo.")


# =========================================================================
# 4. RECORRIDOS E IMPRESION
def ver_base_recursiva():
    # Reinicio el contador para que cada ejecucion comience igual.
    CAJAS.cuentaRcsvBase = 0
    CAJAS.BaseRCSV(CAJAS.listaEstructura)


def obtener_datos_recursivos():
    datos = CAJAS.getData_RCSV(CAJAS.listaEstructura)
    pprint(datos, width=120, sort_dicts=False)


def imprimir_tabla_datos():
    CAJAS.imprDiccDATA()


# =========================================================================
# 5. PRUEBAS COMPLETAS
def ejecutar_pruebas_completas():
    valores_antes = CAJAS.get_VALStrcTK()
    resultados = []

    def comprobar(nombre, condicion):
        resultados.append((nombre, bool(condicion)))
        estado = "OK" if condicion else "ERROR"
        print(f"[{estado:<5}] {nombre}")

    print("\nPRUEBA COMPLETA DE CAJAS")
    try:
        claves_esperadas = CAJAS.getListaPlana_ByEstructura(CAJAS.listaEstructura)
        comprobar("Aplanar la estructura", claves_esperadas == CAJAS.listaKeys)
        comprobar("Todas las claves son unicas", len(set(CAJAS.listaKeys)) == len(CAJAS.listaKeys))
        comprobar("Validar la estructura", CAJAS.validaEstructura())
        comprobar("Obtener una fila", CAJAS.getFila(1) == LISTA_ESTRUCTURA_EJEMPLO[1])

        for clave in CAJAS.listaKeys:
            posicion = CAJAS.getPosicion_ByObj(clave)
            item = CAJAS.getItem_ByPosicion(CAJAS.listaEstructura, posicion)
            comprobar(f"Localizar {clave}", item == clave)

        clave_prueba = CAJAS.listaKeys[0]
        posicion_prueba = CAJAS.getPosicion_ByObj(clave_prueba)
        valor_esperado = CAJAS.getItem_ByPosicion(valores_antes, posicion_prueba)
        comprobar("Consultar un valor", CAJAS.getValue(clave_prueba) == valor_esperado)
        comprobar("Actualizar un valor", CAJAS.updtVal(clave_prueba, "VALOR_DE_PRUEBA"))
        comprobar("Leer el valor actualizado", CAJAS.getValue(clave_prueba) == "VALOR_DE_PRUEBA")
        comprobar("Rechazar una clave inexistente", not CAJAS.updtVal("c:NO_EXISTE", "X"))

        CAJAS.iniValues()
        valores_vacios = CAJAS.getListaPlana_ByEstructura(CAJAS.get_VALStrcTK())
        comprobar("Inicializar todos los valores", all(valor is None for valor in valores_vacios))

        datos = CAJAS.getData_RCSV(CAJAS.listaEstructura)
        comprobar("Generar datos recursivos", len(datos) == len(CAJAS.listaKeys))
        comprobar("Conservar la estructura original", CAJAS.listaEstructura == LISTA_ESTRUCTURA_EJEMPLO)
    except Exception as error:
        resultados.append((f"Excepcion inesperada: {error}", False))
        print(f"[ERROR] Excepcion inesperada: {error}")
    finally:
        # La prueba no debe cambiar los datos que ya tuviera el usuario.
        CAJAS.listaValues = valores_antes

    correctas = sum(resultado for _, resultado in resultados)
    print(f"\nResultado: {correctas}/{len(resultados)} comprobaciones correctas.")
    print("Los valores anteriores a la prueba han sido restaurados.")
    return correctas == len(resultados)


# =========================================================================
# M E N U   P R O G R E S I V O
def crear_menu():
    menu = XindeX()

    # 1- Primero se conoce el ejemplo y el indice que genera.
    menu.addX(
        titulo="MenuPpal",
        padre=None,
        ipadre=None,
        fraseHead="| - M A I N   O V E R   C A J A S - ",
        lst_items=[
            ("Conocer la estructura", None),
            ("Consultar la estructura", None),
            ("Modificar los valores", None),
            ("Recorridos e impresion", None),
            ("Pruebas completas", None),
        ],
    )
    menu.addX(
        titulo="Menu_Estructura",
        padre="MenuPpal",
        ipadre="Conocer la estructura",
        lst_items=[
            ("Ver estructura de ejemplo", ver_estructura_ejemplo),
            ("Ver resumen", ver_resumen_estructura),
            ("Ver claves planas", ver_claves_planas),
            ("Ver indice clave-posicion", ver_indice_clave_posicion),
            ("Ver valores actuales", ver_valores_actuales),
            ("Ver estado completo del objeto", ver_estado_completo),
        ],
    )

    # 2- Despues se consulta desde distintas perspectivas.
    menu.addX(
        titulo="Menu_Consultas",
        padre="MenuPpal",
        ipadre="Consultar la estructura",
        lst_items=[
            ("Obtener fila", obtener_fila),
            ("Buscar posicion de una clave", buscar_posicion),
            ("Obtener item por posicion", obtener_item_por_posicion),
            ("Obtener valor por clave", obtener_valor_por_clave),
            ("Obtener valor por indice", obtener_valor_por_indice),
        ],
    )

    # 3- A continuacion se prueban los cambios sobre listaValues.
    menu.addX(
        titulo="Menu_Valores",
        padre="MenuPpal",
        ipadre="Modificar los valores",
        lst_items=[
            ("Actualizar un valor", actualizar_valor),
            ("Inicializar valores a None", iniciar_valores_caja),
            ("Restaurar valores originales", restaurar_valores_originales),
            ("Ver valores actuales", ver_valores_actuales),
        ],
    )

    # 4- Finalmente se muestran los recorridos y resultados avanzados.
    menu.addX(
        titulo="Menu_Recorridos",
        padre="MenuPpal",
        ipadre="Recorridos e impresion",
        lst_items=[
            ("Ver base recursiva", ver_base_recursiva),
            ("Ver datos recursivos", obtener_datos_recursivos),
            ("Imprimir tabla de datos", imprimir_tabla_datos),
        ],
    )
    menu.addX(
        titulo="Menu_Pruebas",
        padre="MenuPpal",
        ipadre="Pruebas completas",
        lst_items=[("Ejecutar prueba completa automatica", ejecutar_pruebas_completas)],
    )
    return menu


def main():
    print("\nB I E N V E N I D O   A   C A J A S")
    menu = crear_menu()
    retorno = menu.Mystyca(
        titulo="MenuPpal",
        configurado=True,
        execFunc=True,
        tipo_marcador="a",
        execAll=False,
        Loop=True,
        padX=60,
    )
    print(f"::: T H E   E N D ::: {retorno if retorno else 'Menu finalizado'}")


if __name__ == "__main__":
    # ---- Limpio la terminal solo en Windows.
    if os.name == "nt":
        os.system("cls")
    print("\nI N I C I O")
    main()
