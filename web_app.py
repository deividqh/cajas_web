import io
import re
from contextlib import redirect_stderr, redirect_stdout

from pyscript import document, when

import acciones_cajas as ACCIONES
from XindeX.classXindeX import Over_Main


ANSI_PATTERN = re.compile(r"\x1b(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])")
DISABLED_PREFIXES = ("=>", "[")
DISABLED_COMMANDS = ("list", "listar", "stop", "kill", "@", "$")
DEFAULT_PLACEHOLDER = "Escribe una opción, por ejemplo a.1"

# Acceso a los elementos de la terminal web.
terminal_output = document.querySelector("#terminal-output")
runtime_status = document.querySelector("#runtime-status")
command_input = document.querySelector("#command-input")
command_submit = document.querySelector("#command-submit")

PENDING_ACTION = None


def clean_terminal_text(value):
    # Safari muestra texto plano, por eso quitamos los códigos ANSI de Colorama.
    return ANSI_PATTERN.sub("", str(value)).replace("\r", "")


def capture_output(callback, *args, **kwargs):
    # Conservamos los print originales y enviamos su salida a la terminal web.
    buffer = io.StringIO()
    with redirect_stdout(buffer), redirect_stderr(buffer):
        result = callback(*args, **kwargs)
    return result, clean_terminal_text(buffer.getvalue())


def append_output(value):
    text = clean_terminal_text(value)
    if not text:
        return

    current = terminal_output.textContent
    separator = "" if not current or current.endswith("\n") else "\n"
    terminal_output.textContent = f"{current}{separator}{text}"
    terminal_output.scrollTop = terminal_output.scrollHeight


def replace_output(value):
    terminal_output.textContent = clean_terminal_text(value)
    terminal_output.scrollTop = 0


def start_pending(action, prompt, data=None):
    # El mismo campo sirve para responder a las preguntas de las acciones de Cajas.
    global PENDING_ACTION
    PENDING_ACTION = {
        "action": action,
        "data": data or {},
    }
    command_input.placeholder = prompt
    print(f"{prompt}\nEscribe 'cancelar' para volver al menú.")


def finish_pending():
    global PENDING_ACTION
    PENDING_ACTION = None
    command_input.placeholder = DEFAULT_PLACEHOLDER


# Acciones directas del menú.
def accion_ver_estructura():
    ACCIONES.ver_estructura_ejemplo(CAJAS)


def accion_ver_resumen():
    ACCIONES.ver_resumen_estructura(CAJAS)


def accion_ver_claves():
    ACCIONES.ver_claves_planas(CAJAS)


def accion_ver_indice():
    ACCIONES.ver_indice_clave_posicion(CAJAS)


def accion_ver_valores():
    ACCIONES.ver_valores_actuales(CAJAS)


def accion_ver_estado():
    ACCIONES.ver_estado_completo(CAJAS)


def accion_iniciar_valores():
    ACCIONES.iniciar_valores_caja(CAJAS)


def accion_restaurar_valores():
    ACCIONES.restaurar_valores_originales(CAJAS)


def accion_base_recursiva():
    ACCIONES.ver_base_recursiva(CAJAS)


def accion_datos_recursivos():
    ACCIONES.obtener_datos_recursivos(CAJAS)


def accion_tabla_datos():
    ACCIONES.imprimir_tabla_datos(CAJAS)


def accion_pruebas():
    ACCIONES.ejecutar_pruebas_completas(CAJAS)


# Acciones que necesitan una respuesta adicional del usuario.
def solicitar_fila():
    start_pending("fila", "Introduce el índice de la fila")


def solicitar_posicion_clave():
    start_pending("posicion_clave", "Introduce la clave, por ejemplo c:0")


def solicitar_item_posicion():
    start_pending("item_posicion", "Introduce una ruta, por ejemplo 0.1.0.1")


def solicitar_valor_clave():
    start_pending("valor_clave", "Introduce la clave que quieres consultar")


def solicitar_valor_indice():
    start_pending("valor_indice", "Introduce el índice de la clave")


def solicitar_actualizacion():
    start_pending("actualizar_clave", "Introduce la clave que quieres actualizar")


def create_menu():
    # Usamos el motor moderno de XindeX sin iniciar su bucle input().
    menu = Over_Main(tipo_index="a", b_mode_all=True, b_loop=True)

    menu.addX(
        titulo="MenuPpal",
        padre=None,
        ipadre=None,
        lst_items=[
            ("Conocer la estructura", None),
            ("Consultar la estructura", None),
            ("Modificar los valores", None),
            ("Recorridos e impresión", None),
            ("Pruebas completas", None),
        ],
    )
    menu.addX(
        titulo="Menu_Estructura",
        padre="MenuPpal",
        ipadre="Conocer la estructura",
        lst_items=[
            ("Ver estructura de ejemplo", accion_ver_estructura),
            ("Ver resumen", accion_ver_resumen),
            ("Ver claves planas", accion_ver_claves),
            ("Ver índice clave-posición", accion_ver_indice),
            ("Ver valores actuales", accion_ver_valores),
            ("Ver estado completo del objeto", accion_ver_estado),
        ],
    )
    menu.addX(
        titulo="Menu_Consultas",
        padre="MenuPpal",
        ipadre="Consultar la estructura",
        lst_items=[
            ("Obtener fila", solicitar_fila),
            ("Buscar posición de una clave", solicitar_posicion_clave),
            ("Obtener item por posición", solicitar_item_posicion),
            ("Obtener valor por clave", solicitar_valor_clave),
            ("Obtener valor por índice", solicitar_valor_indice),
        ],
    )
    menu.addX(
        titulo="Menu_Valores",
        padre="MenuPpal",
        ipadre="Modificar los valores",
        lst_items=[
            ("Actualizar un valor", solicitar_actualizacion),
            ("Inicializar valores a None", accion_iniciar_valores),
            ("Restaurar valores originales", accion_restaurar_valores),
            ("Ver valores actuales", accion_ver_valores),
        ],
    )
    menu.addX(
        titulo="Menu_Recorridos",
        padre="MenuPpal",
        ipadre="Recorridos e impresión",
        lst_items=[
            ("Ver base recursiva", accion_base_recursiva),
            ("Ver datos recursivos", accion_datos_recursivos),
            ("Imprimir tabla de datos", accion_tabla_datos),
        ],
    )
    menu.addX(
        titulo="Menu_Pruebas",
        padre="MenuPpal",
        ipadre="Pruebas completas",
        lst_items=[
            ("Ejecutar prueba completa automática", accion_pruebas),
        ],
    )
    return menu


def prepare_menu(menu):
    # Reutilizamos los módulos internos de mystyca, pero no entramos en su while True.
    menu.head_datapush = "Cajas Web"
    menu.pad_x = 5
    menu.menu_dvd = menu.get_menudvd(titulo="MenuPpal")
    menu.load_modulo_genetico_x(titulo="MenuPpal")

    _, output = capture_output(
        menu.load_modulo_impresion_x,
        menu_dvd=menu.menu_dvd,
        lista_m_i_l_a_n_p_i_f=menu.lst__men_itm_lev_ape_name_padr_ipadr_func,
        lst_keys=menu.lst_keys,
        lst_opts_ok=menu.lst_opts_ok,
    )
    return output


def response_dictionary(command):
    response = {
        "pre": None,
        "respuesta": command,
        "pos": None,
        "xindex": None,
    }

    if command in ("<", "?", "??", "help", "#"):
        return response

    if command.startswith("="):
        response["pre"] = "="
        response["respuesta"] = command[1:].strip()
    elif command.startswith('"') and command.endswith('"') and len(command) > 1:
        response["pre"] = '"'
        response["respuesta"] = command[1:-1].strip()
        response["pos"] = '"'

    if response["pre"] is None or response["pre"] == "=":
        response["xindex"] = MENU.get_xindex(
            menu_dvd=MENU.menu_dvd,
            dicc_respuesta=response,
            lista_m_i_l_a_n_p_i_f=MENU.lst__men_itm_lev_ape_name_padr_ipadr_func,
        )

    return response


def process_pending(command):
    global PENDING_ACTION

    normalized = command.strip()
    if normalized.lower() == "cancelar":
        finish_pending()
        return "Acción cancelada. Escribe < para volver a mostrar el menú."

    action = PENDING_ACTION["action"]

    if action == "actualizar_clave":
        valid, output = capture_output(ACCIONES.validar_clave, CAJAS, normalized)
        if not valid:
            return f"{output}Vuelve a introducir una clave válida."

        PENDING_ACTION = {
            "action": "actualizar_valor",
            "data": {"clave": normalized},
        }
        command_input.placeholder = "Introduce el nuevo valor"
        return f"Clave seleccionada: {normalized}\nIntroduce el nuevo valor."

    if action == "actualizar_valor":
        clave = PENDING_ACTION["data"]["clave"]
        result, output = capture_output(ACCIONES.actualizar_valor, CAJAS, clave, command)
        if result:
            finish_pending()
        return output

    callbacks = {
        "fila": ACCIONES.obtener_fila,
        "posicion_clave": ACCIONES.buscar_posicion,
        "item_posicion": ACCIONES.obtener_item_por_posicion,
        "valor_clave": ACCIONES.obtener_valor_por_clave,
        "valor_indice": ACCIONES.obtener_valor_por_indice,
    }
    callback = callbacks[action]
    result, output = capture_output(callback, CAJAS, normalized)

    if result:
        finish_pending()
        return output

    return f"{output}Vuelve a intentarlo o escribe 'cancelar'."


def process_command(command):
    normalized = command.strip()

    if PENDING_ACTION is not None:
        return process_pending(command)

    if not normalized:
        return "Escribe una opción antes de ejecutar."

    if normalized == "<<<":
        return "La sesión web permanece abierta. Escribe < para volver a mostrar el menú."

    lowered = normalized.lower()
    if normalized.startswith(DISABLED_PREFIXES) or lowered.startswith(DISABLED_COMMANDS):
        return (
            "Este comando utiliza procesos o funciones propias de la versión CLI. "
            "Está disponible en el repositorio original de Cajas."
        )

    if normalized == "<":
        return prepare_menu(MENU)

    response = response_dictionary(normalized)
    is_direct_command = normalized in ("?", "??", "help", "#")
    is_text_search = response["pre"] == '"'

    if response["xindex"] is None and not is_direct_command and not is_text_search:
        return f"Opción no encontrada: {normalized}"

    _, output = capture_output(
        MENU.terminator_executor,
        dicc_respuesta=response,
        titulo_menu=MENU.menu_dvd.titulo,
    )
    return output or f"Comando procesado: {normalized}"


@when("submit", "#command-form")
def submit_command(event):
    event.preventDefault()
    command = str(command_input.value)
    append_output(f"\n> {command}\n")

    try:
        append_output(process_command(command))
    except Exception as error:
        append_output(f"Error al procesar el comando: {error}")

    command_input.value = ""
    command_input.focus()


try:
    CAJAS, cajas_output = capture_output(ACCIONES.crear_cajas)
    MENU = create_menu()
    menu_output = prepare_menu(MENU)
    initial_output = f"{cajas_output}{menu_output}"
    replace_output(initial_output or "Cajas Web preparado. Escribe una opción.")
    runtime_status.textContent = "Python preparado"
    runtime_status.dataset.state = "ready"
    command_input.disabled = False
    command_submit.disabled = False
    command_input.focus()
except Exception as error:
    replace_output(f"No se pudo iniciar Cajas Web:\n{error}")
    runtime_status.textContent = "Error de inicio"
    runtime_status.dataset.state = "error"
