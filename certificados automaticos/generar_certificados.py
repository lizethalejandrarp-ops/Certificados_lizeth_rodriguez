import os
import pandas as pd
from PIL import Image, ImageDraw, ImageFont

# ==============================
# CONFIGURACIÓN DE RUTAS FIJAS
# ==============================
EXCEL_PATH = r"datos\datos (1).xlsx"
TEMPLATE_PATH = r"plantilla\Certificado Diploma de Reconocimiento Profesional Clásico Dorado y Azul.png"
OUTPUT_DIR = r"certificados"
FONT_PATH = r"fonts\DejaVuSans-Bold.ttf"  # opcional

# ==============================
# FUNCIONES
# ==============================
def generar_certificado(nombre, codigo, proyecto, espacio, template_path, output_path):
    try:
        # Cargar la plantilla
        img = Image.open(template_path).convert("RGB")
        draw = ImageDraw.Draw(img)

        # Cargar fuente
        try:
            font_title = ImageFont.truetype(FONT_PATH, 60)
            font_body = ImageFont.truetype(FONT_PATH, 45)
        except:
            print("⚠️ No se encontró la fuente personalizada. Se usará una fuente por defecto.")
            font_title = ImageFont.load_default()
            font_body = ImageFont.load_default()

        # Posiciones aproximadas (ajústalas según tu plantilla)
        x_nombre, y_nombre = 900, 850
        x_codigo, y_codigo = 900, 950
        x_proyecto, y_proyecto = 900, 1050
        x_espacio, y_espacio = 900, 1150

        # Escribir texto
        draw.text((x_nombre, y_nombre), f"{nombre}", font=font_title, fill="black")
        draw.text((x_codigo, y_codigo), f"Código: {codigo}", font=font_body, fill="black")
        draw.text((x_proyecto, y_proyecto), f"Proyecto: {proyecto}", font=font_body, fill="black")
        draw.text((x_espacio, y_espacio), f"Espacio académico: {espacio}", font=font_body, fill="black")

        # Guardar PDF
        output_file = os.path.join(output_path, f"{nombre}_{codigo}.pdf")
        img.save(output_file, "PDF", resolution=100.0)
        print(f"✅ Certificado generado: {output_file}")

    except Exception as e:
        print(f"❌ Error al generar certificado para {nombre}: {e}")

# ==============================
# PROGRAMA PRINCIPAL
# ==============================
def main():
    print("=== GENERADOR AUTOMÁTICO DE CERTIFICADOS ===")

    # Crear carpeta de salida si no existe
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    print("📘 Leyendo archivo Excel...")
    try:
        df = pd.read_excel(EXCEL_PATH, engine="openpyxl")
    except Exception as e:
        print(f"❌ Error leyendo Excel: {e}")
        return

    print(f"📄 {len(df)} registros encontrados.\n")

    for i, row in df.iterrows():
        nombre = str(row.get("Nombre", "Desconocido"))
        codigo = str(row.get("Código", "0000"))
        proyecto = str(row.get("Proyecto", "No especificado"))
        espacio = str(row.get("Espacio académico", "No especificado"))

        generar_certificado(nombre, codigo, proyecto, espacio, TEMPLATE_PATH, OUTPUT_DIR)

    print("\n🎉 Todos los certificados han sido generados exitosamente.")

if __name__ == "__main__":
    main()
