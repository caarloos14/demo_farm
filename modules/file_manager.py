# modules/file_manager.py

from datetime import datetime


def crear_nombre_demo(tipo_demo, sector):
    """
    Crea un nombre único para la carpeta de la demo.
    """

    fecha = datetime.now().strftime("%Y%m%d_%H%M")
    return f"{tipo_demo}_{sector}_{fecha}"


def crear_carpeta_demo(demos_dir, nombre_demo):
    """
    Crea la carpeta donde se guardará una demo.
    """

    demo_dir = demos_dir / nombre_demo
    demo_dir.mkdir(parents=True, exist_ok=True)

    return demo_dir


def guardar_csv(df, ruta):
    """
    Guarda un DataFrame en formato CSV.
    """

    df.to_csv(
        ruta,
        index=False,
        encoding="utf-8-sig"
    )


def guardar_txt(contenido, ruta):
    """
    Guarda texto en un archivo.
    """

    ruta.write_text(
        contenido,
        encoding="utf-8"
    )