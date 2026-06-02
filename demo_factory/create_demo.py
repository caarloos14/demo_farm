# create_demo.py

from pathlib import Path

from modules.menu import seleccionar_tipo_demo, seleccionar_sector
from modules.fake_data import generar_dataset
from modules.content_generator import (
    generar_idea_reel,
    generar_caption,
    generar_notas,
    generar_readme
)
from modules.file_manager import (
    crear_nombre_demo,
    crear_carpeta_demo,
    guardar_csv,
    guardar_txt
)

from modules.demo_code_generator import generar_main_demo, generar_app_demo
from modules.business_generator import generar_nombre_negocio

BASE_DIR = Path(__file__).resolve().parent
DEMOS_DIR = BASE_DIR / "demos"

DEMOS_DIR.mkdir(exist_ok=True)



def crear_demo():
    """
    Crea una demo básica automáticamente.
    """

    print("\nPROCESSAI STUDIO - DEMO FACTORY")
    print("================================")

    tipo_demo = seleccionar_tipo_demo()
    sector = seleccionar_sector()
    nombre_negocio = generar_nombre_negocio(sector)

    nombre_demo = crear_nombre_demo(tipo_demo, sector)
    demo_dir = crear_carpeta_demo(DEMOS_DIR, nombre_demo)

    outputs_dir = demo_dir / "outputs"
    outputs_dir.mkdir(exist_ok=True)

    df = generar_dataset(tipo_demo, sector, n=30)

    guardar_csv(df, demo_dir / "datos_demo.csv")

    guardar_txt(
        generar_idea_reel(tipo_demo, sector, len(df)),
        demo_dir / "idea_reel.txt"
    )

    guardar_txt(
        generar_caption(tipo_demo, sector),
        demo_dir / "caption_instagram.txt"
    )

    guardar_txt(
        generar_readme(nombre_demo, tipo_demo, sector),
        demo_dir / "README.md"
    )

    guardar_txt(
        generar_notas(),
        demo_dir / "notas.txt"
    )

    guardar_txt(
    generar_main_demo(tipo_demo),
    demo_dir / "main.py"
    )

    guardar_txt(
    generar_app_demo(tipo_demo, sector, nombre_negocio),
    demo_dir / "app.py"
    )

    guardar_txt(
    nombre_negocio,
    demo_dir / "nombre_negocio.txt"
    )

    print("\nDemo creada correctamente.")
    print(f"Carpeta generada: {demo_dir}")
    print(f"Registros generados: {len(df)}")


if __name__ == "__main__":
    crear_demo()