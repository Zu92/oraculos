import os
import csv
import json

# Rutas principales del proyecto
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_DIR = os.path.join(BASE_DIR, 'input')
OUTPUT_DIR = os.path.join(BASE_DIR, 'output')

# Rutas de los archivos HTML que se van a generar (en la raíz del proyecto)
HTML_1 = os.path.join(BASE_DIR, '1seleccion.html')
HTML_3 = os.path.join(BASE_DIR, '3seleccion.html')

def generar_htmls():
    # 1. Comprobar que hay imágenes en la carpeta output
    if not os.path.exists(OUTPUT_DIR):
        print(f"Error: La carpeta 'output' no existe. Ejecuta primero el procesador.py")
        return

    imagenes = [f for f in os.listdir(OUTPUT_DIR) if f.lower().endswith('.jpg')]
    
    if not imagenes:
        print(f"Error: No se encontraron imágenes JPG en la carpeta 'output'.")
        return

    print(f"Se encontraron {len(imagenes)} cartas disponibles.")

    # 2. Cargar descripciones del CSV
    descripciones = {}
    # Buscar cualquier archivo .csv en la carpeta input
    csv_files = [f for f in os.listdir(INPUT_DIR) if f.lower().endswith('.csv')]
    
    if csv_files:
        csv_path = os.path.join(INPUT_DIR, csv_files[0])
        with open(csv_path, mode='r', encoding='utf-8-sig') as f:
            reader = csv.reader(f)
            next(reader, None)  # Saltar el encabezado
            for i, row in enumerate(reader):
                if len(row) >= 2:
                    # Mapea carta_001.jpg -> primera línea del CSV, etc.
                    nombre_img = f"carta_{i+1:03d}.jpg"
                    descripciones[nombre_img] = row[1] # Toma la segunda columna
    else:
        print("Aviso: No se encontró ningún archivo CSV en la carpeta input.")

    # Convertir datos a JSON para usarlos en JavaScript
    js_imagenes = json.dumps(imagenes)
    js_descripciones = json.dumps(descripciones)

    # --- Generar 1seleccion.html ---
    html_1_content = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Tu Carta</title>
    <style>
        body {{
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            height: 100vh;
            margin: 0;
            background-color: #2b2b2b;
            color: #ffffff;
            font-family: 'Georgia', serif;
        }}
        h1 {{
            font-size: 3rem;
            margin-bottom: 40px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
        }}
        img {{
            max-width: 90%;
            max-height: 70vh;
            border-radius: 12px;
            box-shadow: 0 10px 20px rgba(0,0,0,0.6);
            transition: transform 0.3s ease;
        }}
        img:hover {{
            transform: scale(1.05);
        }}
        .descripcion {{
            margin-top: 20px;
            font-size: 1.2rem;
            max-width: 600px;
            text-align: center;
        }}
    </style>
</head>
<body>
    <h1>Tu Carta</h1>
    <div id="contenedor-carta" style="display: flex; flex-direction: column; align-items: center;"></div>

    <script>
        const imagenes = {js_imagenes};
        const descripciones = {js_descripciones};
        
        const cartaAleatoria = imagenes[Math.floor(Math.random() * imagenes.length)];
        const desc = descripciones[cartaAleatoria] || "";
        
        document.getElementById('contenedor-carta').innerHTML = `
            <img src="output/${{cartaAleatoria}}" alt="Tu Carta">
            <p class="descripcion">${{desc}}</p>
        `;
    </script>
</body>
</html>"""

    with open(HTML_1, 'w', encoding='utf-8') as f:
        f.write(html_1_content)
    print(f"-> Archivo generado exitosamente: 1seleccion.html")

    # --- Generar 3seleccion.html ---
    html_3_content = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Tu Tirada</title>
    <style>
        body {{
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            min-height: 100vh;
            margin: 0;
            background-color: #2b2b2b;
            color: #ffffff;
            font-family: 'Georgia', serif;
            padding: 20px;
            box-sizing: border-box;
        }}
        h1 {{
            font-size: 3rem;
            margin-bottom: 40px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
        }}
        .tirada-container {{
            display: flex;
            gap: 30px;
            justify-content: center;
            flex-wrap: wrap;
        }}
        .carta {{
            display: flex;
            flex-direction: column;
            align-items: center;
        }}
        img {{
            max-width: 28vw;
            max-height: 65vh;
            border-radius: 12px;
            box-shadow: 0 10px 20px rgba(0,0,0,0.6);
            transition: transform 0.3s ease;
        }}
        img:hover {{
            transform: scale(1.05);
            z-index: 10;
        }}
        @media (max-width: 768px) {{
            .tirada-container {{
                flex-direction: column;
            }}
            img {{
                max-width: 80vw;
                max-height: none;
            }}
        }}
        .descripcion {{
            margin-top: 15px;
            font-size: 1rem;
            max-width: 250px;
            text-align: center;
            word-wrap: break-word;
        }}
    </style>
</head>
<body>
    <h1>Tu Tirada</h1>
    <div class="tirada-container" id="tirada"></div>

    <script>
        const imagenes = {js_imagenes};
        const descripciones = {js_descripciones};

        function obtenerTresDistintas(arr) {{
            const shuffled = [...arr].sort(() => 0.5 - Math.random());
            return shuffled.slice(0, 3);
        }}

        const seleccionadas = obtenerTresDistintas(imagenes);
        const contenedor = document.getElementById('tirada');

        seleccionadas.forEach(imgName => {{
            const desc = descripciones[imgName] || "";
            const cartaDiv = document.createElement('div');
            cartaDiv.className = 'carta';
            cartaDiv.innerHTML = `
                <div style="display: flex; flex-direction: column; align-items: center; width: 28vw; min-width: 250px;">
                <img src="output/${{imgName}}" alt="Carta">
                <p class="descripcion">${{desc}}</p>
            `;
            contenedor.appendChild(cartaDiv);
        }});
    </script>
</body>
</html>"""

    with open(HTML_3, 'w', encoding='utf-8') as f:
        f.write(html_3_content)
    print(f"-> Archivo generado exitosamente: 3seleccion.html")

if __name__ == "__main__":
    generar_htmls()
