import os
import shutil
import fitz  # PyMuPDF
from PIL import Image

# Rutas relativas a las carpetas input y output
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_DIR = os.path.join(BASE_DIR, 'input')
OUTPUT_DIR = os.path.join(BASE_DIR, 'output')

# --- CONFIGURACIÓN DE MÁRGENES ---
# Ajusta estos valores (en porcentaje de 0.0 a 1.0) según tu PDF para alinear el recorte.
# Por ejemplo, 0.05 significa que el margen es el 5% del tamaño total de la hoja.
MARGIN_LEFT_PERCENT = 0.03   # Margen izquierdo
MARGIN_RIGHT_PERCENT = 0.03  # Margen derecho
MARGIN_TOP_PERCENT = 0.02    # Margen superior
MARGIN_BOTTOM_PERCENT = 0.02 # Margen inferior

def process_pdf(pdf_path, output_dir, filename, global_card_counter, max_cartas):
    try:
        doc = fitz.open(pdf_path)
    except Exception as e:
        print(f"Error al abrir {filename}: {e}")
        return global_card_counter

    # Iterar sobre las páginas
    for page_num in range(len(doc)):
        if global_card_counter > max_cartas:
            break

        # Las páginas impares son la 1, 3, 5... (pero sus índices son 0, 2, 4...)
        if page_num % 2 != 0:
            continue
            
        print(f"  -> Extrayendo cartas de la página {page_num + 1}...")
        page = doc.load_page(page_num)
        
        # Renderizar la página a una imagen de alta resolución (300 DPI)
        zoom = 300 / 72  # Multiplicador para subir la resolución
        mat = fitz.Matrix(zoom, zoom)
        pix = page.get_pixmap(matrix=mat)
        
        # Convertir a una imagen de la librería PIL (Pillow) para recortar
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        W, H = img.size
        
        # Calcular los márgenes en píxeles
        left_margin = W * MARGIN_LEFT_PERCENT
        right_margin = W * MARGIN_RIGHT_PERCENT
        top_margin = H * MARGIN_TOP_PERCENT
        bottom_margin = H * MARGIN_BOTTOM_PERCENT
        
        # Área útil donde está la cuadrícula de cartas
        grid_width = W - left_margin - right_margin
        grid_height = H - top_margin - bottom_margin
        
        # Tamaño individual de cada carta (4 columnas x 4 filas = 16 cartas)
        card_w = grid_width / 4
        card_h = grid_height / 4
        
        for row in range(4):
            for col in range(4):
                if global_card_counter > max_cartas:
                    break

                # Calcular coordenadas (izquierda, arriba, derecha, abajo)
                left = left_margin + (col * card_w)
                top = top_margin + (row * card_h)
                right = left + card_w
                bottom = top + card_h
                
                # Recortar la carta de la imagen de la página entera
                card_img = img.crop((left, top, right, bottom))
                
                # Generar nombre del archivo jpg y guardar secuencialmente
                out_name = f"carta_{global_card_counter:03d}.jpg"
                out_path = os.path.join(output_dir, out_name)
                card_img.save(out_path, "JPEG", quality=95) # Calidad 95/100
                
                global_card_counter += 1
                
    return global_card_counter

def process_files():
    # Nos aseguramos de que las carpetas existan
    os.makedirs(INPUT_DIR, exist_ok=True)
    
    # Limpiar y recrear la carpeta output al inicio de cada ejecución
    if os.path.exists(OUTPUT_DIR):
        print("Limpiando la carpeta 'output'...")
        shutil.rmtree(OUTPUT_DIR)
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Leer el CSV para determinar el máximo de cartas
    max_cartas = float('inf')
    csv_path = os.path.join(INPUT_DIR, 'descripciones.csv')
    if os.path.exists(csv_path):
        import csv
        with open(csv_path, mode='r', encoding='utf-8') as f:
            reader = csv.reader(f)
            lineas = [row for row in reader if row]
            max_cartas = len(lineas)
            print(f"Límite de cartas detectado por CSV: {max_cartas}")

    # Buscamos solo los archivos con formato .pdf en la carpeta de entrada
    archivos = sorted([f for f in os.listdir(INPUT_DIR) if f.lower().endswith('.pdf')])
    
    if not archivos:
        print("No se encontraron archivos PDF en la carpeta 'input'.")
        return
    
    # Contador global para que todos los archivos generados tengan una numeración única
    global_counter = 1
    for filename in archivos:
        if global_counter > max_cartas:
            break

        input_path = os.path.join(INPUT_DIR, filename)
        print(f"\nProcesando: {filename} ...")
        global_counter = process_pdf(input_path, OUTPUT_DIR, filename, global_counter, max_cartas)
        print(f"Archivo finalizado.")

if __name__ == "__main__":
    print("Iniciando el procesamiento de PDFs...")
    process_files()
    print("\nProcesamiento terminado. Revisa la carpeta 'output'.")
