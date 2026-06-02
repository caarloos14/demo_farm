from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes
import re
import pytesseract
from PIL import Image
import io

# Configura el token de tu bot aquí
TOKEN = '7702167287:AAHWGaU_Q-VWicgf0uAmfOkoR2MGvJiMDVk'
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'


# Función para interpretar el mensaje y extraer cantidad a apostar
def interpretar_mensaje(mensaje):
    # Modificar la expresión regular para capturar valores numéricos con o sin 'u'
    match = re.search(r'\b\d+(?:\.\d+)?(?:u)?\b', mensaje)
    if match:
        cantidad = match.group(0)  # Captura el valor completo
        cantidad_numerica = cantidad.replace('u', '')  # Si tiene 'u', la elimina
        return float(cantidad_numerica)  # Devuelve el número como un float
    else:
        print("No se encontró cantidad a apostar en el mensaje.")
        return None

def procesar_imagen_ocr(image_data):
    image = Image.open(io.BytesIO(image_data))
    texto = pytesseract.image_to_string(image)


    try:
        # Extraer los datos
        apuesta = re.search(r'Full Time Result|Asian Handicap|Resultado', texto, re.IGNORECASE)
        equipo_local = re.search(r'(.+?)\s+v', texto)
        equipo_apostar = re.search(r'X\s+(.+?)\s+\d+[.,]?\d*', texto)
        
        # Ajuste para la cuota
        cuota_match = re.search(r'(\d+[.,]?\d*)$', texto, re.MULTILINE)
        if cuota_match:
            cuota = cuota_match.group(1).replace(",", ".")  # Reemplazar coma por punto
        else:
            cuota = "No encontrada"

        # Guardar las variables si se encuentran
        apuesta = apuesta.group(0).strip() if apuesta else "No encontrada"
        equipo_local = equipo_local.group(1).strip() if equipo_local else "No encontrado"
        equipo_apostar = equipo_apostar.group(1).strip() if equipo_apostar else "No encontrado"

        return equipo_local, apuesta, equipo_apostar, cuota

    except Exception as e:
        print("Error al procesar la imagen:", e)
        return None, None, None, None


# Define la función para manejar los mensajes entrantes
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message
    texto_mensaje = message.text or message.caption
    if texto_mensaje:
        cantidad = interpretar_mensaje(texto_mensaje)

    if message.photo:
        photo = await message.photo[-1].get_file()
        image_data = await photo.download_as_bytearray()
        equipo_local, apuesta, equipo_apostar, cuota = procesar_imagen_ocr(image_data)

        # Enviar los datos extraídos al usuario
    await message.reply_text(
            f"Datos extraídos de la imagen:\n"
            f"Equipo Local: {equipo_local}\n"
            f"Apuesta: {apuesta}\n"
            f"Equipo a Apostar: {equipo_apostar}\n"
            f"Cuota: {cuota}\n"
            f"Cantidad a apostar: {cantidad}"
        )

# Configura el bot y empieza a escuchar mensajes
def main():
    application = Application.builder().token(TOKEN).build()
    application.add_handler(MessageHandler(filters.ALL, handle_message))
    application.run_polling()

if __name__ == '__main__':
    main()


