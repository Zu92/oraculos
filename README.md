Proyecto Cartas 🃏
Este proyecto es una herramienta automatizada en Python para extraer cartas individuales desde un archivo PDF y generar tiradas aleatorias interactivas en formato HTML con descripciones personalizadas.

🌟 Características
Procesador de PDF (src/procesador.py):

Extracción inteligente: Filtra y extrae solo las páginas impares del PDF.

Recorte en Cuadrícula: Divide cada página en una cuadrícula de 4x4 (16 cartas por hoja).

Gestión Automática: Limpia la carpeta output/ en cada ejecución para evitar duplicados y guarda las cartas como .jpg secuenciales (carta_001.jpg, etc.).

Ajuste Fino: Márgenes configurables para adaptarse a diferentes diseños de impresión.

Generador de Tiradas HTML (src/generador_html.py):

Integración de Datos: Vincula automáticamente cada imagen con descripciones extraídas de un archivo CSV en la carpeta input/.

Páginas Dinámicas:

1seleccion.html: Muestra una carta al azar con su descripción.

3seleccion.html: Genera una tirada de 3 cartas distintas con sus respectivas interpretaciones.

Diseño Responsivo: Interfaz elegante en modo oscuro, optimizada para dispositivos móviles y escritorio.

📋 Requisitos Previos
Python 3.x instalado.

Dependencias: PyMuPDF (fitz) y Pillow.

🛠️ Instalación y Configuración
Preparar el entorno:

Bash
python3 -m venv .venv
source .venv/bin/activate  # En Windows: .\.venv\Scripts\Activate.ps1
Instalar dependencias:

Bash
pip install -r requirements.txt
🚀 Modo de Uso
1. Preparar los archivos
Coloca en la carpeta input/:

Tu archivo PDF con las cartas.

(Opcional) Un archivo CSV. El script tomará la segunda columna de este archivo para las descripciones de las cartas (la fila 1 se asigna a carta_001.jpg, y así sucesivamente).

2. Ejecutar la extracción
Corta el PDF en imágenes individuales:

Bash
python src/procesador.py
3. Generar la experiencia web
Crea los archivos HTML con la lógica de las tiradas:

Bash
python src/generador_html.py
📁 Estructura del Proyecto
Plaintext
proyectocartas/
├── input/                # PDF original y archivo CSV de descripciones.
├── output/               # Imágenes recortadas (.jpg) generadas.
├── src/                  # Código fuente.
│   ├── procesador.py     # Script de procesamiento de imagen.
│   └── generador_html.py # Script de lógica web y vinculación de datos.
├── requirements.txt      # Dependencias del proyecto.
├── 1seleccion.html       # Web: Tirada de una carta.
├── 3seleccion.html       # Web: Tirada de tres cartas.
└── README.md             # Documentación del proyecto.
Notas de Configuración Avanzada
Ajuste de Recorte: Si los bordes de las cartas no son exactos, modifica los valores de MARGIN_PERCENT en src/procesador.py.

Formato del CSV: Asegúrate de que el CSV no tenga encabezados complicados; el script saltará la primera fila y empezará a leer las descripciones desde la segunda columna de la segunda fila.
Peque�o cambio de prueba desde feature/edit-readme.
