# modules/fake_data.py

from faker import Faker
import pandas as pd
import random


fake = Faker("es_ES")


SERVICIOS_POR_SECTOR = {
    "clinica": [
        "implante dental",
        "ortodoncia",
        "limpieza dental",
        "blanqueamiento",
        "urgencia dental"
    ],
    "gimnasio": [
        "alta mensual",
        "entrenamiento personal",
        "clases dirigidas",
        "plan nutricional",
        "renovación de cuota"
    ],
    "restaurante": [
        "reserva",
        "menú degustación",
        "comida para llevar",
        "evento privado",
        "carta"
    ]
}


MENSAJES_LEADS = [
    "Quiero más información sobre el servicio.",
    "Necesito una cita lo antes posible.",
    "Estoy comparando opciones antes de decidir.",
    "Me interesa contratar este mes.",
    "Quería saber precios y disponibilidad.",
    "Necesito hablar con alguien cuanto antes.",
    "Estoy interesado pero tengo algunas dudas."
]


RESENAS = [
    "La atención fue excelente y el servicio muy rápido.",
    "Tardaron mucho en responderme.",
    "El servicio estuvo bien, pero el precio me pareció alto.",
    "No me solucionaron el problema.",
    "Muy buena experiencia, volvería sin duda.",
    "La atención podría mejorar.",
    "Todo correcto, aunque esperaba algo más personalizado."
]


MENSAJES_CLIENTES = [
    "Quiero reservar una cita para esta semana.",
    "Quería saber los precios.",
    "Tengo una queja sobre el servicio recibido.",
    "Necesito hablar con alguien urgente.",
    "¿Tenéis disponibilidad mañana?",
    "Me gustaría recibir más información.",
    "Quiero cancelar mi reserva."
]


def generar_leads(sector, n=30):
    """
    Genera datos falsos para una demo de lead scoring.
    """

    servicios = SERVICIOS_POR_SECTOR.get(sector, ["servicio general"])

    datos = []

    for _ in range(n):
        datos.append({
            "nombre": fake.name(),
            "email": fake.email(),
            "telefono": fake.phone_number(),
            "servicio": random.choice(servicios),
            "urgencia": random.choice(["alta", "media", "baja"]),
            "presupuesto": random.choice(["alto", "medio", "bajo"]),
            "origen": random.choice(["web", "instagram", "google ads", "facebook"]),
            "mensaje": random.choice(MENSAJES_LEADS),
            "fecha_contacto": fake.date_between(start_date="-30d", end_date="today")
        })

    return pd.DataFrame(datos)


def generar_resenas(sector, n=30):
    """
    Genera datos falsos para una demo de análisis de reseñas.
    """

    datos = []

    for _ in range(n):
        datos.append({
            "cliente": fake.name(),
            "puntuacion": random.randint(1, 5),
            "resena": random.choice(RESENAS),
            "canal": random.choice(["Google", "Tripadvisor", "Instagram", "Web"]),
            "fecha": fake.date_between(start_date="-90d", end_date="today")
        })

    return pd.DataFrame(datos)


def generar_mensajes(sector, n=30):
    """
    Genera datos falsos para una demo de clasificación de mensajes.
    """

    datos = []

    for _ in range(n):
        datos.append({
            "cliente": fake.name(),
            "telefono": fake.phone_number(),
            "canal": random.choice(["WhatsApp", "Instagram", "Formulario web", "Email"]),
            "mensaje": random.choice(MENSAJES_CLIENTES),
            "fecha": fake.date_between(start_date="-15d", end_date="today")
        })

    return pd.DataFrame(datos)


def generar_clientes_abandono(sector, n=30):
    """
    Genera clientes ficticios para una demo de predicción de abandono.
    """

    datos = []

    for _ in range(n):
        datos.append({
            "cliente": fake.name(),
            "email": fake.email(),
            "telefono": fake.phone_number(),
            "dias_sin_actividad": random.randint(0, 60),
            "visitas_ultimo_mes": random.randint(0, 20),
            "pagos_retrasados": random.randint(0, 3),
            "satisfaccion": random.randint(1, 10),
            "antiguedad_meses": random.randint(1, 48),
            "valor_mensual": random.randint(25, 180)
        })

    return pd.DataFrame(datos)


def generar_datos_informe(sector, n=30):
    """
    Genera datos diarios ficticios para una demo de informe automático.
    """

    datos = []

    for _ in range(n):
        datos.append({
            "fecha": fake.date_between(start_date="-30d", end_date="today"),
            "ventas": random.randint(300, 3000),
            "clientes_nuevos": random.randint(0, 25),
            "mensajes_recibidos": random.randint(5, 80),
            "incidencias": random.randint(0, 10),
            "resenas_recibidas": random.randint(0, 15),
            "satisfaccion_media": round(random.uniform(2.5, 5.0), 2)
        })

    df = pd.DataFrame(datos)
    df = df.sort_values(by="fecha")

    return df


def generar_clientes_segmentacion(sector, n=30):
    """
    Genera clientes ficticios para una demo de segmentación.
    """

    intereses = [
        "precio",
        "calidad",
        "rapidez",
        "experiencia premium",
        "promociones",
        "atencion personalizada"
    ]

    datos = []

    for _ in range(n):
        datos.append({
            "cliente": fake.name(),
            "email": fake.email(),
            "edad": random.randint(18, 70),
            "gasto_total": random.randint(50, 3000),
            "compras_realizadas": random.randint(1, 40),
            "dias_desde_ultima_compra": random.randint(0, 180),
            "interes_principal": random.choice(intereses),
            "canal_preferido": random.choice(["Email", "WhatsApp", "Instagram", "Web"])
        })

    return pd.DataFrame(datos)

def generar_dataset(tipo_demo, sector, n=30):
    """
    Decide qué tipo de dataset generar según el tipo de demo elegido.
    """

    if tipo_demo == "lead_scoring":
        return generar_leads(sector, n)

    if tipo_demo == "analizador_resenas":
        return generar_resenas(sector, n)

    if tipo_demo == "clasificador_mensajes":
        return generar_mensajes(sector, n)

    if tipo_demo == "prediccion_abandono":
        return generar_clientes_abandono(sector, n)

    if tipo_demo == "informe_automatico":
        return generar_datos_informe(sector, n)

    if tipo_demo == "segmentacion_clientes":
        return generar_clientes_segmentacion(sector, n)

    return pd.DataFrame()