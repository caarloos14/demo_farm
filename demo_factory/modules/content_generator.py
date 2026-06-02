# modules/content_generator.py


def generar_idea_reel(tipo_demo, sector, n_registros):
    """
    Genera una idea básica para grabar un reel.
    """

    return f"""
DEMO GENERADA AUTOMÁTICAMENTE

Tipo de demo:
{tipo_demo}

Sector:
{sector}

Datos generados:
{n_registros} registros ficticios

IDEA DEL REEL:
Mostrar cómo un negocio del sector {sector} puede usar una demo de {tipo_demo} para convertir datos sueltos en información útil.

ESTRUCTURA DEL REEL:

1. Problema:
El negocio recibe datos, mensajes o clientes potenciales, pero no tiene una forma clara de analizarlos.

2. Entrada:
Se muestran los datos ficticios generados automáticamente.

3. Sistema:
La demo procesa esos datos y los convierte en una salida útil.

4. Resultado:
El negocio puede priorizar, entender o responder mejor.

5. Cierre:
ProcessAI Studio ayuda a negocios a usar IA, datos y automatización para trabajar mejor.
""".strip()


def generar_caption(tipo_demo, sector):
    """
    Genera una descripción básica para Instagram.
    """

    return f"""
Esta demo muestra cómo un negocio del sector {sector} podría usar un sistema de {tipo_demo} para organizar mejor su información.

La idea es sencilla:
partimos de datos ficticios, los analizamos y generamos una salida útil para tomar mejores decisiones.

En ProcessAI Studio trabajamos con IA, automatización inteligente y análisis de datos aplicado a procesos de negocio.
""".strip()


def generar_notas():
    """
    Genera un archivo de notas internas.
    """

    return """
Notas internas de la demo.

Ideas que puedes apuntar aquí:
- Qué parte grabar en pantalla.
- Qué frase usar al principio del reel.
- Qué resultado destacar.
- Qué mejora implementar después.
""".strip()


def generar_readme(nombre_demo, tipo_demo, sector):
    """
    Genera un README básico para documentar la demo.
    """

    return f"""
# {nombre_demo}

## Tipo de demo

{tipo_demo}

## Sector

{sector}

## Objetivo

Esta demo fue generada automáticamente por la Demo Factory de ProcessAI Studio.

Su objetivo es servir como base para crear contenido visual, grabar reels y mostrar ejemplos sencillos de automatización con IA y datos.

## Archivos generados

- datos_demo.csv
- idea_reel.txt
- caption_instagram.txt
- notas.txt
""".strip()