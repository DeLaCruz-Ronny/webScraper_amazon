# Amazon Watches Scraper

Web scraper para extraer información de relojes de hombres menores a $100 en Amazon con interfaz gráfica en Streamlit.

## Características

- Scraping de relojes de hombres en Amazon
- Filtrado automático por precio (menor a $100)
- Extracción de datos: nombre, precio, marca, URL, rating
- Almacenamiento en formato JSON
- Interfaz gráfica interactiva con Streamlit
- Filtros por precio, marca y búsqueda de texto
- Múltiples opciones de ordenamiento
- Vista en tarjetas o tabla

## Instalación

1. Instalar las dependencias:

**En Windows (PowerShell):**
```bash
py -m pip install -r requirements.txt
```

**En Linux/Mac:**
```bash
pip install -r requirements.txt
```

## Uso

### Paso 1: Ejecutar el Scraper

Primero, ejecuta el scraper para extraer los datos de Amazon:

**En Windows:**
```bash
py scraper.py
```

**En Linux/Mac:**
```bash
python scraper.py
```

Esto creará un archivo `watches_data.json` con todos los relojes encontrados.

**Nota:** El scraping puede tomar varios minutos dependiendo del número de páginas configuradas.

### Paso 2: Ejecutar la Interfaz Gráfica

Una vez que tengas el archivo JSON, ejecuta la aplicación Streamlit:

**En Windows:**
```bash
py -m streamlit run app.py
```

**En Linux/Mac:**
```bash
streamlit run app.py
```

Se abrirá automáticamente en tu navegador en `http://localhost:8501`

## Funcionalidades de la Interfaz

### Filtros Disponibles:
- **Rango de precio:** Slider para filtrar entre $0 y $100
- **Marca:** Selección múltiple de marcas disponibles
- **Búsqueda:** Campo de texto para buscar por nombre

### Opciones de Ordenamiento:
- Precio (menor a mayor)
- Precio (mayor a menor)
- Nombre (A-Z)
- Nombre (Z-A)

### Modos de Vista:
- **Tarjetas:** Vista detallada con toda la información
- **Tabla:** Vista compacta en formato tabla

### Estadísticas:
- Total de relojes en la base de datos
- Relojes filtrados según criterios
- Precio promedio de los productos filtrados

## Estructura de Archivos

```
webScraper_amazon/
├── scraper.py           # Script de web scraping
├── app.py              # Aplicación Streamlit
├── requirements.txt    # Dependencias del proyecto
├── README.md          # Documentación
└── watches_data.json  # Datos extraídos (generado)
```

## Datos Extraídos

Cada reloj contiene la siguiente información:

```json
{
  "name": "Nombre del reloj",
  "price": 49.99,
  "brand": "Marca",
  "url": "https://amazon.com/...",
  "rating": "4.5 de 5 estrellas",
  "reviews_count": "1,234"
}
```

## Configuración del Scraper

En `scraper.py` puedes modificar:

- `max_pages`: Número de páginas a scrapear (línea 151)
- Headers HTTP para simular diferentes navegadores
- Tiempo de espera entre requests

## Consideraciones

- Amazon puede bloquear requests si se hacen demasiadas peticiones rápidamente
- El scraper incluye pausas aleatorias entre páginas para evitar bloqueos
- Los datos pueden variar según la disponibilidad en Amazon
- Se recomienda usar con moderación y respetar los términos de servicio de Amazon

## Tecnologías Utilizadas

- **Python 3.x**
- **BeautifulSoup4:** Parsing de HTML
- **Requests:** Peticiones HTTP
- **Streamlit:** Interfaz gráfica interactiva
- **Pandas:** Manipulación de datos
- **JSON:** Almacenamiento de datos

## Troubleshooting

### El scraper no encuentra productos
- Verifica tu conexión a internet
- Amazon puede estar bloqueando las peticiones
- Intenta aumentar el tiempo de espera entre páginas

### La interfaz no carga datos
- Asegúrate de haber ejecutado primero `scraper.py`
- Verifica que existe el archivo `watches_data.json`
- Revisa que el JSON tenga formato válido

### Error de importación de módulos
- En Windows ejecuta: `py -m pip install -r requirements.txt`
- En Linux/Mac ejecuta: `pip install -r requirements.txt`
- Verifica que estás usando Python 3.7 o superior

### Error "pip no se reconoce" en Windows
- Usa `py -m pip` en lugar de `pip`
- O usa `python -m pip` en lugar de `pip`
- O agrega Python Scripts a tu PATH de Windows
