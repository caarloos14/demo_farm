# modules/business_generator.py

import random


NOMBRES_POR_SECTOR = {
    "clinica": [
        "Clínica Sonrisa Norte",
        "Dental Nova",
        "Clínica Boca Clara",
        "Sonrisa Vital",
        "Clínica Dental Armonía"
    ],
    "gimnasio": [
        "NorteFit Club",
        "Iron Pulse Gym",
        "FitCore Studio",
        "UrbanFit Center",
        "Alpha Training Club"
    ],
    "restaurante": [
        "La Normanda",
        "Mesa Norte",
        "Brasa Clara",
        "Bistro Alameda",
        "Casa Roble"
    ],
    "inmobiliaria": [
        "NorteHome Inmobiliaria",
        "Habita Nova",
        "Raíz Urbana",
        "Punto Hogar",
        "Alameda Properties"
    ],
    "academia": [
        "Aula Norte",
        "Academia Nova",
        "Centro Estudio 360",
        "Aula Clara",
        "MentorLab Academy"
    ]
}


def generar_nombre_negocio(sector):
    """
    Genera un nombre ficticio de negocio según el sector.
    """

    nombres = NOMBRES_POR_SECTOR.get(
        sector,
        ["ProcessAI Demo Business", "Nova Business", "Norte Studio"]
    )

    return random.choice(nombres)