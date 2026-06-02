# ProcessAI Studio - Demo Factory

Demo Factory es una herramienta interna de ProcessAI Studio para generar demos sencillas de automatización, inteligencia artificial y análisis de datos aplicados a negocios.

El objetivo principal del proyecto es poder crear rápidamente pequeñas demos visuales que sirvan como material para contenido, reels, presentaciones comerciales y pruebas de concepto.

La herramienta permite seleccionar un tipo de demo y un sector de negocio. A partir de esa selección, genera automáticamente:

- Datos ficticios.
- Un script de procesamiento.
- Una interfaz visual en Streamlit.
- Resultados procesados.
- Material básico para preparar contenido.
- Un negocio ficticio asociado a la demo.

---

## Objetivo del proyecto

El objetivo de esta Demo Factory no es crear aplicaciones finales para clientes, sino producir demos rápidas, claras y visuales.

Estas demos sirven para mostrar casos de uso como:

- Priorización automática de clientes potenciales.
- Análisis de reseñas.
- Clasificación de mensajes.
- Predicción de abandono de clientes.
- Informes automáticos de negocio.
- Segmentación inteligente de clientes.

La idea es poder generar muchas demos pequeñas, enseñarlas de forma visual y después, si alguna interesa, convertirla en una versión más avanzada.

---

## Estructura del proyecto

```txt
demo_factory/
│
├── create_demo.py
├── README.md
├── requirements.txt
│
├── assets/
│
├── data/
│
├── demos/
│   └── aquí se generan automáticamente las demos
│
├── modules/
│   ├── __init__.py
│   ├── menu.py
│   ├── fake_data.py
│   ├── file_manager.py
│   ├── content_generator.py
│   ├── business_generator.py
│   └── demo_code_generator.py
│
└── templates/