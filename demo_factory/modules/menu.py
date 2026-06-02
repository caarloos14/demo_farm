# modules/menu.py

TIPOS_DEMO = {
    "1": "lead_scoring",
    "2": "analizador_resenas",
    "3": "clasificador_mensajes",
    "4": "prediccion_abandono",
    "5": "informe_automatico",
    "6": "segmentacion_clientes"
}
SECTORES = {
    "1": "clinica",
    "2": "gimnasio",
    "3": "restaurante"
}


def mostrar_opciones(titulo, opciones):
    """
    Muestra opciones numeradas en la terminal.
    """

    print("\n" + titulo)
    print("-" * len(titulo))

    for numero, nombre in opciones.items():
        print(f"{numero}. {nombre}")


def pedir_opcion(opciones, mensaje):
    """
    Pide una opción por terminal hasta que el usuario escriba una válida.
    """

    while True:
        opcion = input(mensaje).strip()

        if opcion in opciones:
            return opciones[opcion]

        print("Opción no válida. Prueba otra vez.")


def seleccionar_tipo_demo():
    """
    Permite seleccionar el tipo de demo.
    """

    mostrar_opciones("Selecciona el tipo de demo", TIPOS_DEMO)
    return pedir_opcion(TIPOS_DEMO, "\nElige una opción: ")


def seleccionar_sector():
    """
    Permite seleccionar el sector de negocio.
    """

    mostrar_opciones("Selecciona el sector", SECTORES)
    return pedir_opcion(SECTORES, "\nElige una opción: ")