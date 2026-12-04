import copy
from pprint import pprint

from classCajasDraw import CajasDraw


# Estructura usada en todas las opciones de la demostración web.
LISTA_ESTRUCTURA_EJEMPLO = [
    [["c:0", "c:x"], [["f:3", "f:A"], "c:4"], ["f:5", "f:9"]],
    ["c:1", "c:6", "c:M"],
    ["c:2", "c:7", "c:8"],
]


def crear_cajas():
    # La clase conserva la estructura original y una copia con los valores.
    return CajasDraw(listaEstructura=LISTA_ESTRUCTURA_EJEMPLO)


def ver_estructura_ejemplo(cajas):
    print("\nESTRUCTURA DE EJEMPLO")
    pprint(cajas.listaEstructura, width=100, sort_dicts=False)


def ver_resumen_estructura(cajas):
    print("\nRESUMEN DE LA ESTRUCTURA")
    print(f"Filas de primer nivel : {cajas.numFilas}")
    print(f"Listas internas       : {cajas.numListasInternas}")
    print(f"Número de claves      : {len(cajas.listaKeys)}")
    print(f"Prefijos válidos      : {cajas.get_lst_valid_char()}")


def ver_claves_planas(cajas):
    print("\nCLAVES EN ORDEN DE RECORRIDO")
    for indice, clave in enumerate(cajas.listaKeys):
        print(f"[{indice:02}] {clave}")


def ver_indice_clave_posicion(cajas):
    print("\nÍNDICE COMPLETO: CLAVE -> POSICIÓN")
    for clave, posicion in cajas.dictEstructura.items():
        print(f"{clave:<6} -> {posicion}")


def ver_valores_actuales(cajas):
    print("\nLISTA DE VALORES ACTUALES")
    pprint(cajas.get_VALStrcTK(), width=100, sort_dicts=False)


def ver_estado_completo(cajas):
    print(cajas)


def obtener_fila(cajas, texto_indice):
    indice = validar_indice(texto_indice, cajas.numFilas)
    if indice is None:
        return False

    print(f"Fila {indice}: {cajas.getFila(indice)}")
    return True


def buscar_posicion(cajas, clave):
    if not validar_clave(cajas, clave):
        return False

    print(f"Posición de {clave}: {cajas.getPosicion_ByObj(clave)}")
    return True


def obtener_item_por_posicion(cajas, texto_posicion):
    try:
        posicion = [int(indice) for indice in texto_posicion.split(".")]
    except ValueError:
        print("Posición no válida. Usa solamente números y puntos, por ejemplo 0.1.0.1.")
        return False

    item = cajas.getItem_ByPosicion(cajas.listaEstructura, posicion)
    if item is None:
        print(f"No existe ningún elemento en la posición {posicion}.")
        return False

    print(f"Item en {posicion}: {item}")
    return True


def obtener_valor_por_clave(cajas, clave):
    if not validar_clave(cajas, clave):
        return False

    print(f"Valor de {clave}: {cajas.getValue(clave)}")
    return True


def obtener_valor_por_indice(cajas, texto_indice):
    indice = validar_indice(texto_indice, len(cajas.listaKeys))
    if indice is None:
        return False

    clave = cajas.listaKeys[indice]
    print(f"Índice {indice} -> {clave} -> {cajas.getValue(clave)}")
    return True


def actualizar_valor(cajas, clave, nuevo_valor):
    if not validar_clave(cajas, clave):
        return False

    if cajas.updtVal(clave, nuevo_valor):
        print(f"Valor actualizado. {clave} -> {cajas.getValue(clave)}")
        return True

    print(f"No se pudo actualizar {clave}.")
    return False


def iniciar_valores_caja(cajas):
    cajas.iniValues()
    print("Todos los valores han sido inicializados a None.")


def restaurar_valores_originales(cajas):
    cajas.listaValues = copy.deepcopy(cajas.listaEstructura)
    print("Los valores vuelven a coincidir con la estructura de ejemplo.")


def ver_base_recursiva(cajas):
    # Reiniciamos el contador para que cada ejecución comience igual.
    cajas.cuentaRcsvBase = 0
    cajas.BaseRCSV(cajas.listaEstructura)


def obtener_datos_recursivos(cajas):
    datos = cajas.getData_RCSV(cajas.listaEstructura)
    pprint(datos, width=120, sort_dicts=False)


def imprimir_tabla_datos(cajas):
    cajas.imprDiccDATA()


def ejecutar_pruebas_completas(cajas):
    valores_antes = cajas.get_VALStrcTK()
    resultados = []

    def comprobar(nombre, condicion):
        resultados.append((nombre, bool(condicion)))
        estado = "OK" if condicion else "ERROR"
        print(f"[{estado:<5}] {nombre}")

    print("\nPRUEBA COMPLETA DE CAJAS")
    try:
        claves_esperadas = cajas.getListaPlana_ByEstructura(cajas.listaEstructura)
        comprobar("Aplanar la estructura", claves_esperadas == cajas.listaKeys)
        comprobar("Todas las claves son únicas", len(set(cajas.listaKeys)) == len(cajas.listaKeys))
        comprobar("Validar la estructura", cajas.validaEstructura())
        comprobar("Obtener una fila", cajas.getFila(1) == LISTA_ESTRUCTURA_EJEMPLO[1])

        for clave in cajas.listaKeys:
            posicion = cajas.getPosicion_ByObj(clave)
            item = cajas.getItem_ByPosicion(cajas.listaEstructura, posicion)
            comprobar(f"Localizar {clave}", item == clave)

        clave_prueba = cajas.listaKeys[0]
        posicion_prueba = cajas.getPosicion_ByObj(clave_prueba)
        valor_esperado = cajas.getItem_ByPosicion(valores_antes, posicion_prueba)
        comprobar("Consultar un valor", cajas.getValue(clave_prueba) == valor_esperado)
        comprobar("Actualizar un valor", cajas.updtVal(clave_prueba, "VALOR_DE_PRUEBA"))
        comprobar("Leer el valor actualizado", cajas.getValue(clave_prueba) == "VALOR_DE_PRUEBA")
        comprobar("Rechazar una clave inexistente", not cajas.updtVal("c:NO_EXISTE", "X"))

        cajas.iniValues()
        valores_vacios = cajas.getListaPlana_ByEstructura(cajas.get_VALStrcTK())
        comprobar("Inicializar todos los valores", all(valor is None for valor in valores_vacios))

        datos = cajas.getData_RCSV(cajas.listaEstructura)
        comprobar("Generar datos recursivos", len(datos) == len(cajas.listaKeys))
        comprobar("Conservar la estructura original", cajas.listaEstructura == LISTA_ESTRUCTURA_EJEMPLO)
    except Exception as error:
        resultados.append((f"Excepción inesperada: {error}", False))
        print(f"[ERROR] Excepción inesperada: {error}")
    finally:
        # La prueba no debe cambiar los datos que ya tuviera el usuario.
        cajas.listaValues = valores_antes

    correctas = sum(resultado for _, resultado in resultados)
    print(f"\nResultado: {correctas}/{len(resultados)} comprobaciones correctas.")
    print("Los valores anteriores a la prueba han sido restaurados.")
    return correctas == len(resultados)


def validar_clave(cajas, clave):
    if clave in cajas.listaKeys:
        return True

    print(f"La clave '{clave}' no existe.")
    return False


def validar_indice(texto_indice, limite):
    try:
        indice = int(texto_indice)
    except ValueError:
        print(f"'{texto_indice}' no es un índice numérico.")
        return None

    if 0 <= indice < limite:
        return indice

    print(f"Índice fuera de rango. Usa un valor entre 0 y {limite - 1}.")
    return None
