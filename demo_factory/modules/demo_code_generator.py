# modules/demo_code_generator.py


def generar_main_demo(tipo_demo):
    """
    Genera el código del archivo main.py según el tipo de demo.
    """

    if tipo_demo == "lead_scoring":
        return generar_main_lead_scoring()

    if tipo_demo == "analizador_resenas":
        return generar_main_analizador_resenas()

    if tipo_demo == "clasificador_mensajes":
        return generar_main_clasificador_mensajes()

    if tipo_demo == "prediccion_abandono":
        return generar_main_prediccion_abandono()

    if tipo_demo == "informe_automatico":
        return generar_main_informe_automatico()

    if tipo_demo == "segmentacion_clientes":
        return generar_main_segmentacion_clientes()


    return generar_main_generico()


def generar_app_demo(tipo_demo, sector, nombre_negocio):
    """
    Genera una interfaz visual bonita para la demo.
    """

    return generar_app_visual(tipo_demo, sector, nombre_negocio)


def generar_app_visual(tipo_demo, sector, nombre_negocio):
    return f'''
from pathlib import Path
import pandas as pd
import streamlit as st


BASE_DIR = Path(__file__).resolve().parent
RESULTS_FILE = BASE_DIR / "outputs" / "resultados.csv"
DATA_FILE = BASE_DIR / "datos_demo.csv"

TIPO_DEMO = "{tipo_demo}"
SECTOR = "{sector}"
NOMBRE_NEGOCIO = "{nombre_negocio}"


st.set_page_config(
    page_title=f"{{NOMBRE_NEGOCIO}} | Demo ProcessAI Studio",
    layout="wide"
)


st.markdown("""
<style>
    .main {{
        background-color: #f7f8fb;
    }}

    .block-container {{
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1200px;
    }}

    .hero-card {{
        background: linear-gradient(135deg, #111827 0%, #1f2937 55%, #374151 100%);
        padding: 2rem;
        border-radius: 24px;
        color: white;
        margin-bottom: 1.5rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.18);
    }}

    .hero-title {{
        font-size: 2.2rem;
        font-weight: 800;
        margin-bottom: 0.4rem;
    }}

    .hero-subtitle {{
        font-size: 1.05rem;
        opacity: 0.88;
        margin-bottom: 1rem;
    }}

    .pill {{
        display: inline-block;
        padding: 0.35rem 0.8rem;
        border-radius: 999px;
        background-color: rgba(255,255,255,0.14);
        margin-right: 0.5rem;
        font-size: 0.85rem;
    }}

    .section-card {{
        background-color: white;
        padding: 1.4rem;
        border-radius: 20px;
        border: 1px solid #e5e7eb;
        box-shadow: 0 6px 18px rgba(15,23,42,0.06);
        margin-bottom: 1.2rem;
    }}

    .section-title {{
        font-size: 1.25rem;
        font-weight: 750;
        color: #111827;
        margin-bottom: 0.6rem;
    }}

    .small-text {{
        color: #6b7280;
        font-size: 0.95rem;
    }}

    .recommendation {{
        background-color: #ecfdf5;
        border: 1px solid #bbf7d0;
        color: #065f46;
        padding: 1rem;
        border-radius: 16px;
        font-weight: 600;
    }}

    .warning-box {{
        background-color: #fff7ed;
        border: 1px solid #fed7aa;
        color: #9a3412;
        padding: 1rem;
        border-radius: 16px;
        font-weight: 600;
    }}

    div[data-testid="stMetric"] {{
        background-color: white;
        border: 1px solid #e5e7eb;
        padding: 1rem;
        border-radius: 18px;
        box-shadow: 0 4px 14px rgba(15,23,42,0.05);
    }}
    .kpi-card {{
        background: #ffffff;
        border: 1px solid #e5e7eb;
        border-radius: 22px;
        padding: 1.25rem 1.35rem;
        min-height: 120px;
        box-shadow: 0 14px 30px rgba(15,23,42,0.07);
        transition: all 0.2s ease;
    }}

    .kpi-card:hover {{
        transform: translateY(-2px);
        box-shadow: 0 18px 40px rgba(15,23,42,0.10);
    }}

    .kpi-card-highlight {{
        background: linear-gradient(135deg, #10b981 0%, #0ea5e9 100%);
        border: none;
        color: white;
    }}

    .kpi-label {{
        font-size: 0.9rem;
        font-weight: 700;
        color: #64748b;
        margin-bottom: 0.65rem;
    }}

    .kpi-card-highlight .kpi-label {{
        color: rgba(255,255,255,0.88);
    }}

    .kpi-value {{
        font-size: 2.05rem;
        font-weight: 950;
        line-height: 1;
        color: #020617;
        margin-bottom: 0.7rem;
    }}

    .kpi-card-highlight .kpi-value {{
        color: white;
    }}

    .kpi-subtitle {{
        font-size: 0.83rem;
        font-weight: 650;
        color: #64748b;
    }}

    .kpi-card-highlight .kpi-subtitle {{
        color: rgba(255,255,255,0.90);
    }}
</style>
""", unsafe_allow_html=True)


def cargar_datos():
    if RESULTS_FILE.exists():
        return pd.read_csv(RESULTS_FILE), True

    if DATA_FILE.exists():
        return pd.read_csv(DATA_FILE), False

    return None, False


def mostrar_metricas_lead_scoring(df):
    total = len(df)

    if "prioridad" in df.columns:
        alta = len(df[df["prioridad"] == "Alta"])
        media = len(df[df["prioridad"] == "Media"])
        baja = len(df[df["prioridad"] == "Baja"])
    else:
        alta = media = baja = 0

    mostrar_kpis([
        {{"label": "Leads analizados", "value": total, "subtitle": "Registros procesados"}},
        {{"label": "Prioridad alta", "value": alta, "subtitle": "Responder primero", "highlight": True}},
        {{"label": "Prioridad media", "value": media, "subtitle": "Seguimiento activo"}},
        {{"label": "Prioridad baja", "value": baja, "subtitle": "Menor urgencia"}},
    ])

def mostrar_metricas_resenas(df):
    total = len(df)

    if "sentimiento" in df.columns:
        positivas = len(df[df["sentimiento"] == "Positiva"])
        neutras = len(df[df["sentimiento"] == "Neutra"])
        negativas = len(df[df["sentimiento"] == "Negativa"])
    else:
        positivas = neutras = negativas = 0

    mostrar_kpis([
        {{"label": "Reseñas analizadas", "value": total, "subtitle": "Opiniones procesadas"}},
        {{"label": "Positivas", "value": positivas, "subtitle": "Buena experiencia", "highlight": True}},
        {{"label": "Neutras", "value": neutras, "subtitle": "Mejora posible"}},
        {{"label": "Negativas", "value": negativas, "subtitle": "Requieren atención"}},
    ])

def mostrar_metricas_mensajes(df):
    total = len(df)

    if "intencion" in df.columns:
        reservas = len(df[df["intencion"] == "Reserva"])
        precios = len(df[df["intencion"] == "Consulta de precio"])
        quejas = len(df[df["intencion"] == "Queja"])
        urgentes = len(df[df["intencion"] == "Urgente"])
    else:
        reservas = precios = quejas = urgentes = 0

    mostrar_kpis([
        {{"label": "Mensajes", "value": total, "subtitle": "Entradas analizadas"}},
        {{"label": "Reservas", "value": reservas, "subtitle": "Intención comercial", "highlight": True}},
        {{"label": "Precios", "value": precios, "subtitle": "Consultas económicas"}},
        {{"label": "Quejas", "value": quejas, "subtitle": "Revisar atención"}},
        {{"label": "Urgentes", "value": urgentes, "subtitle": "Responder primero"}},
    ])

def obtener_titulo_demo():
    if TIPO_DEMO == "lead_scoring":
        return "Lead Scoring inteligente"

    if TIPO_DEMO == "analizador_resenas":
        return "Análisis automático de reseñas"

    if TIPO_DEMO == "clasificador_mensajes":
        return "Clasificador automático de mensajes"

    if TIPO_DEMO == "prediccion_abandono":
        return "Predicción de abandono de clientes"

    if TIPO_DEMO == "informe_automatico":
        return "Informe automático de negocio"

    if TIPO_DEMO == "segmentacion_clientes":
        return "Segmentación inteligente de clientes"

    return "Demo de automatización inteligente"


def obtener_descripcion_demo():
    if TIPO_DEMO == "lead_scoring":
        return "Sistema para priorizar clientes potenciales según urgencia, intención y valor comercial."

    if TIPO_DEMO == "analizador_resenas":
        return "Sistema para analizar opiniones de clientes, detectar sentimiento y localizar problemas frecuentes."

    if TIPO_DEMO == "clasificador_mensajes":
        return "Sistema para ordenar mensajes entrantes según la intención del cliente."

    return "Sistema de demostración para convertir datos en decisiones útiles."


def obtener_recomendacion(df):
    if TIPO_DEMO == "lead_scoring" and "prioridad" in df.columns:
        alta = len(df[df["prioridad"] == "Alta"])
        return f"Responder primero a los {{alta}} contactos de prioridad alta para no perder oportunidades comerciales."

    if TIPO_DEMO == "analizador_resenas" and "problema_detectado" in df.columns:
        problema = df["problema_detectado"].value_counts().idxmax()
        return f"Revisar primero el área de '{{problema}}', porque es el patrón más repetido en las reseñas."

    if TIPO_DEMO == "clasificador_mensajes" and "intencion" in df.columns:
        urgentes = len(df[df["intencion"] == "Urgente"])
        quejas = len(df[df["intencion"] == "Queja"])
        return f"Priorizar {{urgentes}} mensajes urgentes y {{quejas}} quejas antes que las consultas generales."

    if TIPO_DEMO == "prediccion_abandono" and "nivel_riesgo" in df.columns:
        alto = len(df[df["nivel_riesgo"] == "Alto"])
        return f"Contactar primero a los {{alto}} clientes con riesgo alto para intentar retenerlos."

    if TIPO_DEMO == "informe_automatico" and "estado_dia" in df.columns:
        revisar = len(df[df["estado_dia"] == "Revisar"])
        return f"Revisar los {{revisar}} días marcados como críticos y analizar sus incidencias."

    if TIPO_DEMO == "segmentacion_clientes" and "segmento" in df.columns:
        segmento = df["segmento"].value_counts().idxmax()
        return f"Crear una acción comercial específica para el segmento más frecuente: {{segmento}}."

    return "Ejecuta primero el procesamiento para obtener una recomendación automática."

def metric_card(label, value, subtitle="", highlight=False):
    clase = "kpi-card kpi-card-highlight" if highlight else "kpi-card"

    st.markdown(f"""
    <div class="{{clase}}">
        <div class="kpi-label">{{label}}</div>
        <div class="kpi-value">{{value}}</div>
        <div class="kpi-subtitle">{{subtitle}}</div>
    </div>
    """, unsafe_allow_html=True)


def mostrar_kpis(cards):
    cols = st.columns(len(cards))

    for i, card in enumerate(cards):
        with cols[i]:
            metric_card(
                card["label"],
                card["value"],
                card.get("subtitle", ""),
                card.get("highlight", False)
            )


df, datos_procesados = cargar_datos()

iniciales = "".join([p[0] for p in NOMBRE_NEGOCIO.split()[:2]]).upper()

st.sidebar.markdown(f"""
<div class="sidebar-brand">
    <div class="brand-logo">{{iniciales}}</div>
    <div>
        <div class="brand-name">{{NOMBRE_NEGOCIO}}</div>
        <div class="brand-subtitle">Panel interno</div>
    </div>
</div>

<div class="side-item-active">📊 Panel principal</div>
<div class="side-item">👥 Clientes</div>
<div class="side-item">💬 Mensajes</div>
<div class="side-item">📈 Métricas</div>
<div class="side-item">⚙️ Ajustes</div>
""", unsafe_allow_html=True)

st.sidebar.divider()

if datos_procesados:
    st.sidebar.success("Sistema activo")
else:
    st.sidebar.warning("Pendiente de procesar")

st.sidebar.write(f"Sector: {{SECTOR}}")
st.sidebar.write(f"Tipo: {{TIPO_DEMO}}")

if datos_procesados:
    st.sidebar.success("Datos procesados")
else:
    st.sidebar.warning("Pendiente de procesar")

st.markdown("""
<style>
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header {{visibility: hidden;}}

    .stApp {{
        background: #f4f7fb;
    }}

    .block-container {{
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1280px;
    }}

    section[data-testid="stSidebar"] {{
        background: #071524;
        border-right: 1px solid rgba(255,255,255,0.06);
    }}

    section[data-testid="stSidebar"] * {{
        color: #e5eef8;
    }}

    .sidebar-brand {{
        display: flex;
        align-items: center;
        gap: 0.9rem;
        margin-bottom: 2rem;
    }}

    .brand-logo {{
        width: 56px;
        height: 56px;
        border-radius: 16px;
        background: linear-gradient(135deg, #16c784 0%, #06a8f4 100%);
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: 900;
        font-size: 1.05rem;
        box-shadow: 0 12px 28px rgba(6,168,244,0.25);
    }}

    .brand-name {{
        font-weight: 850;
        font-size: 1.15rem;
        color: white;
        line-height: 1.1;
    }}

    .brand-subtitle {{
        color: #9fb2c7;
        font-size: 0.85rem;
        margin-top: 0.25rem;
    }}

    .side-item {{
        padding: 0.9rem 1rem;
        border-radius: 14px;
        margin-bottom: 0.45rem;
        color: #cbd5e1;
        font-weight: 650;
        background: transparent;
    }}

    .side-item-active {{
        padding: 0.9rem 1rem;
        border-radius: 14px;
        margin-bottom: 0.45rem;
        color: white;
        font-weight: 800;
        background: linear-gradient(135deg, #10b981 0%, #0ea5e9 100%);
        box-shadow: 0 12px 26px rgba(14,165,233,0.25);
    }}

    .topbar {{
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        margin-bottom: 1.4rem;
    }}

    .kicker {{
        color: #0284c7;
        font-size: 0.78rem;
        font-weight: 900;
        letter-spacing: 0.14rem;
        text-transform: uppercase;
        margin-bottom: 0.35rem;
    }}

    .page-title {{
        color: #0f172a;
        font-size: 2.2rem;
        font-weight: 900;
        line-height: 1.08;
        margin: 0;
    }}

    .top-actions {{
        display: flex;
        gap: 0.7rem;
    }}

    .fake-button {{
        display: inline-block;
        background: white;
        border: 1px solid #e2e8f0;
        color: #0f172a;
        padding: 0.8rem 1.1rem;
        border-radius: 14px;
        font-weight: 800;
        box-shadow: 0 8px 20px rgba(15,23,42,0.06);
    }}

    .fake-button-primary {{
        display: inline-block;
        background: linear-gradient(135deg, #10b981 0%, #0ea5e9 100%);
        color: white;
        padding: 0.8rem 1.1rem;
        border-radius: 14px;
        font-weight: 850;
        box-shadow: 0 12px 26px rgba(14,165,233,0.22);
    }}

    .hero-card {{
        background: #071524;
        border-radius: 28px;
        padding: 2.4rem 2.6rem;
        color: white;
        margin-bottom: 1.6rem;
        position: relative;
        overflow: hidden;
        box-shadow: 0 20px 45px rgba(15,23,42,0.18);
    }}

    .hero-card::after {{
        content: "";
        position: absolute;
        width: 270px;
        height: 270px;
        right: -70px;
        top: -70px;
        border-radius: 50%;
        background: rgba(20,184,166,0.28);
    }}

    .status-pill {{
        position: absolute;
        top: 2.2rem;
        right: 2.2rem;
        padding: 0.65rem 1rem;
        border-radius: 999px;
        background: rgba(255,255,255,0.12);
        border: 1px solid rgba(255,255,255,0.14);
        color: white;
        font-weight: 750;
        z-index: 2;
    }}

    .status-dot {{
        display: inline-block;
        width: 10px;
        height: 10px;
        background: #22c55e;
        border-radius: 50%;
        margin-right: 0.45rem;
        box-shadow: 0 0 0 6px rgba(34,197,94,0.16);
    }}

    .hero-small {{
        color: #38bdf8;
        font-size: 0.82rem;
        font-weight: 900;
        letter-spacing: 0.13rem;
        text-transform: uppercase;
        margin-bottom: 1rem;
    }}

    .hero-title {{
        max-width: 780px;
        font-size: 2rem;
        font-weight: 900;
        line-height: 1.18;
        margin-bottom: 1rem;
        position: relative;
        z-index: 2;
    }}

    .hero-desc {{
        max-width: 800px;
        color: #cbd5e1;
        font-size: 1.02rem;
        line-height: 1.65;
        position: relative;
        z-index: 2;
    }}

    div[data-testid="stMetric"] {{
        background: white;
        border: 1px solid #e5e7eb;
        border-radius: 22px;
        padding: 1.25rem 1.35rem;
        box-shadow: 0 14px 30px rgba(15,23,42,0.07);
    }}

    div[data-testid="stMetricLabel"] {{
        color: #64748b;
        font-weight: 750;
    }}

    div[data-testid="stMetricValue"] {{
        color: #020617;
        font-size: 2rem;
        font-weight: 900;
    }}

    .metric-highlight {{
        background: linear-gradient(135deg, #10b981 0%, #0ea5e9 100%);
        color: white;
        padding: 1.4rem;
        border-radius: 22px;
        box-shadow: 0 14px 30px rgba(14,165,233,0.2);
    }}

    .section-card {{
        background: white;
        border: 1px solid #e5e7eb;
        border-radius: 24px;
        padding: 1.35rem;
        box-shadow: 0 14px 35px rgba(15,23,42,0.07);
        margin-bottom: 1.4rem;
    }}

    .section-title {{
        font-size: 1.2rem;
        font-weight: 900;
        color: #0f172a;
        margin-bottom: 0.8rem;
    }}

    .recommendation {{
        background: linear-gradient(135deg, #ecfdf5 0%, #dff7ff 100%);
        border: 1px solid #bae6fd;
        color: #064e3b;
        padding: 1.1rem;
        border-radius: 18px;
        font-weight: 800;
        line-height: 1.5;
    }}

    .value-card {{
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        color: #334155;
        padding: 1.1rem;
        border-radius: 18px;
        line-height: 1.6;
        font-weight: 600;
    }}

    .warning-box {{
        background: #fff7ed;
        border: 1px solid #fdba74;
        color: #9a3412;
        padding: 1rem;
        border-radius: 18px;
        font-weight: 800;
        margin-bottom: 1rem;
    }}

    .stTextInput input, .stSelectbox div[data-baseweb="select"] {{
        border-radius: 16px;
    }}

    div[data-testid="stDataFrame"] {{
        border-radius: 18px;
        overflow: hidden;
    }}
</style>
""", unsafe_allow_html=True)

if df is None:
    st.error("No se encontraron datos para mostrar.")
    st.stop()


if not datos_procesados:
    st.markdown("""
    <div class="warning-box">
        La demo todavía no está procesada. Ejecuta primero: python main.py
    </div>
    """, unsafe_allow_html=True)


st.markdown(f"""
<div class="section-card">
    <div class="section-title">Qué hace esta demo</div>
    <div class="small-text">{{obtener_descripcion_demo()}}</div>
</div>
""", unsafe_allow_html=True)


if TIPO_DEMO == "lead_scoring":
    mostrar_metricas_lead_scoring(df)

elif TIPO_DEMO == "analizador_resenas":
    mostrar_metricas_resenas(df)

elif TIPO_DEMO == "clasificador_mensajes":
    mostrar_metricas_mensajes(df)

elif TIPO_DEMO == "prediccion_abandono" and "nivel_riesgo" in df.columns:
    total = len(df)
    alto = len(df[df["nivel_riesgo"] == "Alto"])
    medio = len(df[df["nivel_riesgo"] == "Medio"])
    bajo = len(df[df["nivel_riesgo"] == "Bajo"])

    mostrar_kpis([
        {{"label": "Clientes analizados", "value": total, "subtitle": "Base evaluada"}},
        {{"label": "Riesgo alto", "value": alto, "subtitle": "Acción inmediata", "highlight": True}},
        {{"label": "Riesgo medio", "value": medio, "subtitle": "Seguimiento preventivo"}},
        {{"label": "Riesgo bajo", "value": bajo, "subtitle": "Clientes estables"}},
    ])

elif TIPO_DEMO == "informe_automatico" and "ventas" in df.columns:
    ventas_totales = int(df["ventas"].sum())
    clientes_nuevos = int(df["clientes_nuevos"].sum())
    incidencias = int(df["incidencias"].sum())
    satisfaccion = round(df["satisfaccion_media"].mean(), 2)

    mostrar_kpis([
        {{"label": "Ventas totales", "value": ventas_totales, "subtitle": "Ingresos acumulados", "highlight": True}},
        {{"label": "Clientes nuevos", "value": clientes_nuevos, "subtitle": "Crecimiento reciente"}},
        {{"label": "Incidencias", "value": incidencias, "subtitle": "Puntos a revisar"}},
        {{"label": "Satisfacción", "value": satisfaccion, "subtitle": "Media de valoraciones"}},
    ])

elif TIPO_DEMO == "segmentacion_clientes" and "segmento" in df.columns:
    total = len(df)
    vip = len(df[df["segmento"] == "Cliente VIP"])
    dormidos = len(df[df["segmento"] == "Cliente dormido"])
    frecuentes = len(df[df["segmento"] == "Cliente frecuente"])

    mostrar_kpis([
        {{"label": "Clientes analizados", "value": total, "subtitle": "Base segmentada"}},
        {{"label": "VIP", "value": vip, "subtitle": "Mayor valor", "highlight": True}},
        {{"label": "Dormidos", "value": dormidos, "subtitle": "Reactivar campaña"}},
        {{"label": "Frecuentes", "value": frecuentes, "subtitle": "Fidelización"}},
    ])

else:
    st.metric("Registros", len(df))


st.markdown("")


col_a, col_b = st.columns([2, 1])

with col_a:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Datos analizados</div>', unsafe_allow_html=True)

    df_mostrar = df.copy()

    if TIPO_DEMO == "lead_scoring" and "prioridad" in df.columns:
        filtro = st.selectbox("Filtrar por prioridad", ["Todas"] + sorted(df["prioridad"].dropna().unique().tolist()))
        if filtro != "Todas":
            df_mostrar = df[df["prioridad"] == filtro]

    elif TIPO_DEMO == "analizador_resenas" and "sentimiento" in df.columns:
        filtro = st.selectbox("Filtrar por sentimiento", ["Todas"] + sorted(df["sentimiento"].dropna().unique().tolist()))
        if filtro != "Todas":
            df_mostrar = df[df["sentimiento"] == filtro]

    elif TIPO_DEMO == "clasificador_mensajes" and "intencion" in df.columns:
        filtro = st.selectbox("Filtrar por intención", ["Todas"] + sorted(df["intencion"].dropna().unique().tolist()))
        if filtro != "Todas":
            df_mostrar = df[df["intencion"] == filtro]

    elif TIPO_DEMO == "prediccion_abandono" and "nivel_riesgo" in df.columns:
        filtro = st.selectbox("Filtrar por riesgo", ["Todos"] + sorted(df["nivel_riesgo"].dropna().unique().tolist()))
        if filtro != "Todos":
            df_mostrar = df[df["nivel_riesgo"] == filtro]

    elif TIPO_DEMO == "informe_automatico" and "estado_dia" in df.columns:
        filtro = st.selectbox("Filtrar por estado", ["Todos"] + sorted(df["estado_dia"].dropna().unique().tolist()))
        if filtro != "Todos":
            df_mostrar = df[df["estado_dia"] == filtro]

    elif TIPO_DEMO == "segmentacion_clientes" and "segmento" in df.columns:
        filtro = st.selectbox("Filtrar por segmento", ["Todos"] + sorted(df["segmento"].dropna().unique().tolist()))
        if filtro != "Todos":
            df_mostrar = df[df["segmento"] == filtro]

    st.dataframe(df_mostrar, use_container_width=True, height=420)
    st.markdown('</div>', unsafe_allow_html=True)

with col_b:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Recomendación automática</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="recommendation">{{obtener_recomendacion(df)}}</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    if datos_procesados:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">Exportar resultados</div>', unsafe_allow_html=True)

        csv = df.to_csv(index=False).encode("utf-8-sig")

        st.download_button(
            label="Descargar CSV",
            data=csv,
            file_name="resultados_demo.csv",
            mime="text/csv"
        )

        st.markdown('</div>', unsafe_allow_html=True)


if datos_procesados:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Visualización rápida</div>', unsafe_allow_html=True)

    if TIPO_DEMO == "lead_scoring" and "prioridad" in df.columns:
        st.bar_chart(df["prioridad"].value_counts())

    elif TIPO_DEMO == "analizador_resenas" and "sentimiento" in df.columns:
        st.bar_chart(df["sentimiento"].value_counts())

    elif TIPO_DEMO == "clasificador_mensajes" and "intencion" in df.columns:
        st.bar_chart(df["intencion"].value_counts())
    
    elif TIPO_DEMO == "prediccion_abandono" and "nivel_riesgo" in df.columns:
        st.bar_chart(df["nivel_riesgo"].value_counts())

    elif TIPO_DEMO == "informe_automatico" and "ventas" in df.columns:
        df_grafico = df[["fecha", "ventas"]].copy()
        df_grafico = df_grafico.set_index("fecha")
        st.line_chart(df_grafico)

    elif TIPO_DEMO == "segmentacion_clientes" and "segmento" in df.columns:
        st.bar_chart(df["segmento"].value_counts())

    else:
        st.write("No hay gráfico disponible para esta demo.")

    st.markdown('</div>', unsafe_allow_html=True)


st.markdown(f"""
<div class="section-card">
    <div class="section-title">Valor para el negocio</div>
    <div class="small-text">
        Esta demo muestra cómo un negocio como <b>{{NOMBRE_NEGOCIO}}</b> podría transformar datos dispersos en información accionable.
        El objetivo no es solo mostrar datos, sino ayudar a decidir mejor, priorizar tareas y reducir trabajo manual.
    </div>
</div>
""", unsafe_allow_html=True)
'''.strip()

# ======================================================
# MAIN.PY - LEAD SCORING
# ======================================================

def generar_main_lead_scoring():
    return r'''
from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "datos_demo.csv"
OUTPUTS_DIR = BASE_DIR / "outputs"

OUTPUTS_DIR.mkdir(exist_ok=True)


def calcular_score(row):
    score = 0

    if row["urgencia"] == "alta":
        score += 40
    elif row["urgencia"] == "media":
        score += 25
    else:
        score += 10

    if row["presupuesto"] == "alto":
        score += 35
    elif row["presupuesto"] == "medio":
        score += 20
    else:
        score += 5

    if row["origen"] in ["web", "google ads"]:
        score += 20
    else:
        score += 10

    mensaje = str(row["mensaje"]).lower()

    palabras_clave = [
        "urgente",
        "lo antes posible",
        "este mes",
        "cuanto antes",
        "contratar"
    ]

    if any(palabra in mensaje for palabra in palabras_clave):
        score += 10

    return min(score, 100)


def clasificar_prioridad(score):
    if score >= 75:
        return "Alta"
    elif score >= 45:
        return "Media"
    else:
        return "Baja"


def main():
    df = pd.read_csv(DATA_FILE)

    df["score"] = df.apply(calcular_score, axis=1)
    df["prioridad"] = df["score"].apply(clasificar_prioridad)

    df = df.sort_values(by="score", ascending=False)

    df.to_csv(OUTPUTS_DIR / "resultados.csv", index=False, encoding="utf-8-sig")

    total = len(df)
    alta = len(df[df["prioridad"] == "Alta"])
    media = len(df[df["prioridad"] == "Media"])
    baja = len(df[df["prioridad"] == "Baja"])
    mejor = df.iloc[0]

    resumen = f"""
RESUMEN DE RESULTADOS

Total de leads analizados: {total}

Prioridad alta: {alta}
Prioridad media: {media}
Prioridad baja: {baja}

Lead más importante:
{mejor['nombre']} - Score {mejor['score']} - Prioridad {mejor['prioridad']}

Interpretación:
El sistema permite ordenar automáticamente los contactos para que el negocio sepa a quién responder primero.
""".strip()

    (OUTPUTS_DIR / "resumen_resultados.txt").write_text(resumen, encoding="utf-8")

    print("Demo procesada correctamente.")
    print(f"Resultados guardados en: {OUTPUTS_DIR}")


if __name__ == "__main__":
    main()
'''.strip()


# ======================================================
# MAIN.PY - ANALIZADOR DE RESEÑAS
# ======================================================

def generar_main_analizador_resenas():
    return r'''
from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "datos_demo.csv"
OUTPUTS_DIR = BASE_DIR / "outputs"

OUTPUTS_DIR.mkdir(exist_ok=True)


def clasificar_sentimiento(puntuacion):
    if puntuacion >= 4:
        return "Positiva"
    elif puntuacion == 3:
        return "Neutra"
    else:
        return "Negativa"


def detectar_problema(resena):
    texto = str(resena).lower()

    if "tardaron" in texto or "rápido" in texto:
        return "Tiempo de respuesta"
    if "precio" in texto or "alto" in texto:
        return "Precio"
    if "atención" in texto:
        return "Atención al cliente"
    if "problema" in texto:
        return "Resolución de incidencias"

    return "Sin problema claro"


def main():
    df = pd.read_csv(DATA_FILE)

    df["sentimiento"] = df["puntuacion"].apply(clasificar_sentimiento)
    df["problema_detectado"] = df["resena"].apply(detectar_problema)

    df.to_csv(OUTPUTS_DIR / "resultados.csv", index=False, encoding="utf-8-sig")

    total = len(df)
    positivas = len(df[df["sentimiento"] == "Positiva"])
    neutras = len(df[df["sentimiento"] == "Neutra"])
    negativas = len(df[df["sentimiento"] == "Negativa"])

    problema_mas_frecuente = df["problema_detectado"].value_counts().idxmax()

    resumen = f"""
RESUMEN DE RESULTADOS

Total de reseñas analizadas: {total}

Reseñas positivas: {positivas}
Reseñas neutras: {neutras}
Reseñas negativas: {negativas}

Problema más frecuente:
{problema_mas_frecuente}

Interpretación:
El sistema permite detectar rápidamente qué opinan los clientes y cuáles son los problemas más repetidos.
""".strip()

    (OUTPUTS_DIR / "resumen_resultados.txt").write_text(resumen, encoding="utf-8")

    print("Demo procesada correctamente.")
    print(f"Resultados guardados en: {OUTPUTS_DIR}")


if __name__ == "__main__":
    main()
'''.strip()


# ======================================================
# MAIN.PY - CLASIFICADOR DE MENSAJES
# ======================================================

def generar_main_clasificador_mensajes():
    return r'''
from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "datos_demo.csv"
OUTPUTS_DIR = BASE_DIR / "outputs"

OUTPUTS_DIR.mkdir(exist_ok=True)


def clasificar_intencion(mensaje):
    texto = str(mensaje).lower()

    if "reservar" in texto or "cita" in texto or "disponibilidad" in texto:
        return "Reserva"
    if "precio" in texto or "precios" in texto:
        return "Consulta de precio"
    if "queja" in texto or "problema" in texto:
        return "Queja"
    if "urgente" in texto or "hablar con alguien" in texto:
        return "Urgente"
    if "cancelar" in texto:
        return "Cancelación"

    return "Información general"


def main():
    df = pd.read_csv(DATA_FILE)

    df["intencion"] = df["mensaje"].apply(clasificar_intencion)

    df.to_csv(OUTPUTS_DIR / "resultados.csv", index=False, encoding="utf-8-sig")

    total = len(df)
    reservas = len(df[df["intencion"] == "Reserva"])
    precios = len(df[df["intencion"] == "Consulta de precio"])
    quejas = len(df[df["intencion"] == "Queja"])
    urgentes = len(df[df["intencion"] == "Urgente"])

    resumen = f"""
RESUMEN DE RESULTADOS

Total de mensajes analizados: {total}

Reservas: {reservas}
Consultas de precio: {precios}
Quejas: {quejas}
Urgentes: {urgentes}

Interpretación:
El sistema permite organizar automáticamente los mensajes entrantes según la intención del cliente.
""".strip()

    (OUTPUTS_DIR / "resumen_resultados.txt").write_text(resumen, encoding="utf-8")

    print("Demo procesada correctamente.")
    print(f"Resultados guardados en: {OUTPUTS_DIR}")


if __name__ == "__main__":
    main()
'''.strip()

# ======================================================
# MAIN.PY - PREDICCIÓN DE ABANDONO
# ======================================================

def generar_main_prediccion_abandono():
    return r'''
from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "datos_demo.csv"
OUTPUTS_DIR = BASE_DIR / "outputs"

OUTPUTS_DIR.mkdir(exist_ok=True)


def calcular_riesgo(row):
    score = 0

    if row["dias_sin_actividad"] >= 45:
        score += 35
    elif row["dias_sin_actividad"] >= 20:
        score += 25
    elif row["dias_sin_actividad"] >= 10:
        score += 10

    if row["visitas_ultimo_mes"] <= 2:
        score += 30
    elif row["visitas_ultimo_mes"] <= 5:
        score += 15

    if row["pagos_retrasados"] >= 2:
        score += 20
    elif row["pagos_retrasados"] == 1:
        score += 10

    if row["satisfaccion"] <= 4:
        score += 25
    elif row["satisfaccion"] <= 6:
        score += 10

    return min(score, 100)


def clasificar_riesgo(score):
    if score >= 70:
        return "Alto"
    elif score >= 40:
        return "Medio"
    else:
        return "Bajo"


def recomendar_accion(nivel_riesgo):
    if nivel_riesgo == "Alto":
        return "Contactar de forma personalizada y ofrecer incentivo de retención"
    elif nivel_riesgo == "Medio":
        return "Enviar seguimiento preventivo y revisar satisfacción"
    else:
        return "Mantener comunicación habitual"


def main():
    df = pd.read_csv(DATA_FILE)

    df["riesgo_abandono"] = df.apply(calcular_riesgo, axis=1)
    df["nivel_riesgo"] = df["riesgo_abandono"].apply(clasificar_riesgo)
    df["accion_recomendada"] = df["nivel_riesgo"].apply(recomendar_accion)

    df = df.sort_values(by="riesgo_abandono", ascending=False)

    df.to_csv(OUTPUTS_DIR / "resultados.csv", index=False, encoding="utf-8-sig")

    total = len(df)
    alto = len(df[df["nivel_riesgo"] == "Alto"])
    medio = len(df[df["nivel_riesgo"] == "Medio"])
    bajo = len(df[df["nivel_riesgo"] == "Bajo"])
    cliente_mas_riesgo = df.iloc[0]

    resumen = f"""
RESUMEN DE RESULTADOS

Clientes analizados: {total}

Riesgo alto: {alto}
Riesgo medio: {medio}
Riesgo bajo: {bajo}

Cliente con mayor riesgo:
{cliente_mas_riesgo['cliente']} - Riesgo {cliente_mas_riesgo['riesgo_abandono']} - Nivel {cliente_mas_riesgo['nivel_riesgo']}

Interpretación:
El sistema permite detectar clientes que podrían abandonar antes de que ocurra y activar acciones de retención.
""".strip()

    (OUTPUTS_DIR / "resumen_resultados.txt").write_text(resumen, encoding="utf-8")

    print("Demo procesada correctamente.")
    print(f"Resultados guardados en: {OUTPUTS_DIR}")


if __name__ == "__main__":
    main()
'''.strip()

# ======================================================
# MAIN.PY - INFORME AUTOMATICO
# ======================================================

def generar_main_informe_automatico():
    return r'''
from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "datos_demo.csv"
OUTPUTS_DIR = BASE_DIR / "outputs"

OUTPUTS_DIR.mkdir(exist_ok=True)


def detectar_estado(row):
    if row["incidencias"] >= 7 or row["satisfaccion_media"] < 3.2:
        return "Revisar"
    elif row["ventas"] >= 2000 and row["satisfaccion_media"] >= 4:
        return "Buen rendimiento"
    else:
        return "Normal"


def generar_alerta(row):
    if row["incidencias"] >= 7:
        return "Incidencias elevadas"
    if row["satisfaccion_media"] < 3.2:
        return "Satisfacción baja"
    if row["ventas"] >= 2000:
        return "Día con ventas altas"
    return "Sin alerta relevante"


def main():
    df = pd.read_csv(DATA_FILE)

    df["estado_dia"] = df.apply(detectar_estado, axis=1)
    df["alerta"] = df.apply(generar_alerta, axis=1)

    df.to_csv(OUTPUTS_DIR / "resultados.csv", index=False, encoding="utf-8-sig")

    ventas_totales = df["ventas"].sum()
    clientes_nuevos = df["clientes_nuevos"].sum()
    mensajes = df["mensajes_recibidos"].sum()
    incidencias = df["incidencias"].sum()
    satisfaccion = round(df["satisfaccion_media"].mean(), 2)
    dias_revisar = len(df[df["estado_dia"] == "Revisar"])

    resumen = f"""
INFORME AUTOMÁTICO DEL NEGOCIO

Ventas totales: {ventas_totales}
Clientes nuevos: {clientes_nuevos}
Mensajes recibidos: {mensajes}
Incidencias totales: {incidencias}
Satisfacción media: {satisfaccion}

Días que requieren revisión: {dias_revisar}

Interpretación:
El sistema resume la actividad reciente del negocio y detecta días que requieren atención.
""".strip()

    (OUTPUTS_DIR / "resumen_resultados.txt").write_text(resumen, encoding="utf-8")

    print("Demo procesada correctamente.")
    print(f"Resultados guardados en: {OUTPUTS_DIR}")


if __name__ == "__main__":
    main()
'''.strip()

# ======================================================
# MAIN.PY - SEGMENTACIÓN DE CLIENTES
# ======================================================

def generar_main_segmentacion_clientes():
    return r'''
from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "datos_demo.csv"
OUTPUTS_DIR = BASE_DIR / "outputs"

OUTPUTS_DIR.mkdir(exist_ok=True)


def asignar_segmento(row):
    if row["gasto_total"] >= 1800 and row["compras_realizadas"] >= 15:
        return "Cliente VIP"

    if row["dias_desde_ultima_compra"] >= 90:
        return "Cliente dormido"

    if row["compras_realizadas"] >= 12:
        return "Cliente frecuente"

    if row["gasto_total"] <= 250:
        return "Cliente sensible al precio"

    return "Cliente estándar"


def calcular_valor_cliente(row):
    score = 0

    if row["gasto_total"] >= 1800:
        score += 40
    elif row["gasto_total"] >= 800:
        score += 25
    else:
        score += 10

    if row["compras_realizadas"] >= 15:
        score += 35
    elif row["compras_realizadas"] >= 6:
        score += 20
    else:
        score += 5

    if row["dias_desde_ultima_compra"] <= 30:
        score += 20
    elif row["dias_desde_ultima_compra"] <= 90:
        score += 10

    return min(score, 100)


def recomendar_campana(segmento):
    if segmento == "Cliente VIP":
        return "Oferta premium personalizada"
    if segmento == "Cliente dormido":
        return "Campaña de reactivación"
    if segmento == "Cliente frecuente":
        return "Programa de fidelización"
    if segmento == "Cliente sensible al precio":
        return "Promoción con descuento"
    return "Comunicación general"


def main():
    df = pd.read_csv(DATA_FILE)

    df["segmento"] = df.apply(asignar_segmento, axis=1)
    df["valor_cliente"] = df.apply(calcular_valor_cliente, axis=1)
    df["campana_recomendada"] = df["segmento"].apply(recomendar_campana)

    df = df.sort_values(by="valor_cliente", ascending=False)

    df.to_csv(OUTPUTS_DIR / "resultados.csv", index=False, encoding="utf-8-sig")

    total = len(df)
    segmento_principal = df["segmento"].value_counts().idxmax()
    clientes_vip = len(df[df["segmento"] == "Cliente VIP"])
    clientes_dormidos = len(df[df["segmento"] == "Cliente dormido"])

    resumen = f"""
RESUMEN DE SEGMENTACIÓN

Clientes analizados: {total}

Segmento más frecuente:
{segmento_principal}

Clientes VIP: {clientes_vip}
Clientes dormidos: {clientes_dormidos}

Interpretación:
El sistema permite dividir la base de clientes en grupos para tomar mejores decisiones comerciales y de marketing.
""".strip()

    (OUTPUTS_DIR / "resumen_resultados.txt").write_text(resumen, encoding="utf-8")

    print("Demo procesada correctamente.")
    print(f"Resultados guardados en: {OUTPUTS_DIR}")


if __name__ == "__main__":
    main()
'''.strip()

# ======================================================
# MAIN.PY - GENÉRICO
# ======================================================

def generar_main_generico():
    return r'''
from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "datos_demo.csv"
OUTPUTS_DIR = BASE_DIR / "outputs"

OUTPUTS_DIR.mkdir(exist_ok=True)


def main():
    df = pd.read_csv(DATA_FILE)
    df.to_csv(OUTPUTS_DIR / "resultados.csv", index=False, encoding="utf-8-sig")

    print("Demo genérica procesada correctamente.")


if __name__ == "__main__":
    main()
'''.strip()


# ======================================================
# APP.PY - LEAD SCORING
# ======================================================

def generar_app_lead_scoring():
    return r'''
from pathlib import Path
import pandas as pd
import streamlit as st


BASE_DIR = Path(__file__).resolve().parent
RESULTS_FILE = BASE_DIR / "outputs" / "resultados.csv"


st.set_page_config(
    page_title="Lead Scoring Demo",
    layout="wide"
)

st.title("Lead Scoring con IA")
st.write("Sistema de priorización automática de clientes potenciales.")

if not RESULTS_FILE.exists():
    st.warning("Primero ejecuta: python main.py")
    st.stop()

df = pd.read_csv(RESULTS_FILE)

total = len(df)
alta = len(df[df["prioridad"] == "Alta"])
media = len(df[df["prioridad"] == "Media"])
baja = len(df[df["prioridad"] == "Baja"])

col1, col2, col3, col4 = st.columns(4)
col1.metric("Leads analizados", total)
col2.metric("Prioridad alta", alta)
col3.metric("Prioridad media", media)
col4.metric("Prioridad baja", baja)

st.divider()

st.subheader("Ranking de oportunidades")
st.dataframe(df, use_container_width=True)

st.divider()

mejor = df.iloc[0]

st.subheader("Mejor oportunidad detectada")
st.success(f"{mejor['nombre']} - Score {mejor['score']} - Prioridad {mejor['prioridad']}")

st.info("Esta demo muestra cómo un negocio puede responder primero a los contactos con mayor valor comercial.")
'''.strip()


# ======================================================
# APP.PY - ANALIZADOR DE RESEÑAS
# ======================================================

def generar_app_analizador_resenas():
    return r'''
from pathlib import Path
import pandas as pd
import streamlit as st


BASE_DIR = Path(__file__).resolve().parent
RESULTS_FILE = BASE_DIR / "outputs" / "resultados.csv"


st.set_page_config(
    page_title="Analizador de Reseñas Demo",
    layout="wide"
)

st.title("Analizador de reseñas con IA")
st.write("Sistema para detectar opinión de clientes y problemas frecuentes.")

if not RESULTS_FILE.exists():
    st.warning("Primero ejecuta: python main.py")
    st.stop()

df = pd.read_csv(RESULTS_FILE)

total = len(df)
positivas = len(df[df["sentimiento"] == "Positiva"])
neutras = len(df[df["sentimiento"] == "Neutra"])
negativas = len(df[df["sentimiento"] == "Negativa"])

col1, col2, col3, col4 = st.columns(4)
col1.metric("Reseñas analizadas", total)
col2.metric("Positivas", positivas)
col3.metric("Neutras", neutras)
col4.metric("Negativas", negativas)

st.divider()

st.subheader("Reseñas analizadas")
st.dataframe(df, use_container_width=True)

st.divider()

st.subheader("Problemas más frecuentes")
problemas = df["problema_detectado"].value_counts()
st.bar_chart(problemas)

st.info("Esta demo muestra cómo un negocio puede detectar rápidamente qué problemas se repiten en sus reseñas.")
'''.strip()


# ======================================================
# APP.PY - CLASIFICADOR DE MENSAJES
# ======================================================

def generar_app_clasificador_mensajes():
    return r'''
from pathlib import Path
import pandas as pd
import streamlit as st


BASE_DIR = Path(__file__).resolve().parent
RESULTS_FILE = BASE_DIR / "outputs" / "resultados.csv"


st.set_page_config(
    page_title="Clasificador de Mensajes Demo",
    layout="wide"
)

st.title("Clasificador automático de mensajes")
st.write("Sistema para organizar mensajes de clientes según su intención.")

if not RESULTS_FILE.exists():
    st.warning("Primero ejecuta: python main.py")
    st.stop()

df = pd.read_csv(RESULTS_FILE)

total = len(df)
reservas = len(df[df["intencion"] == "Reserva"])
precios = len(df[df["intencion"] == "Consulta de precio"])
quejas = len(df[df["intencion"] == "Queja"])
urgentes = len(df[df["intencion"] == "Urgente"])

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Mensajes", total)
col2.metric("Reservas", reservas)
col3.metric("Precios", precios)
col4.metric("Quejas", quejas)
col5.metric("Urgentes", urgentes)

st.divider()

st.subheader("Mensajes clasificados")
st.dataframe(df, use_container_width=True)

st.divider()

st.subheader("Distribución de intenciones")
intenciones = df["intencion"].value_counts()
st.bar_chart(intenciones)

st.info("Esta demo muestra cómo un negocio puede ordenar automáticamente los mensajes entrantes.")
'''.strip()


# ======================================================
# APP.PY - GENÉRICA
# ======================================================

def generar_app_generica():
    return r'''
from pathlib import Path
import pandas as pd
import streamlit as st


BASE_DIR = Path(__file__).resolve().parent
RESULTS_FILE = BASE_DIR / "outputs" / "resultados.csv"


st.set_page_config(
    page_title="Demo ProcessAI Studio",
    layout="wide"
)

st.title("Demo ProcessAI Studio")

if not RESULTS_FILE.exists():
    st.warning("Primero ejecuta: python main.py")
    st.stop()

df = pd.read_csv(RESULTS_FILE)

st.dataframe(df, use_container_width=True)
'''.strip()