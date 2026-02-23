from pathlib import Path
import xml.etree.ElementTree as ET

# Directorio que contiene los archivos XML
directorio = Path('path/to/datos_raw/medline/dublin_core_extended')

# Crear el directorio de salida si no existe
directorio_salida = Path('path/to/datos_raw/txt_raw/medline')
directorio_salida.mkdir(exist_ok=True)

# Inicialización de diccionarios para almacenar el contenido
contenido_ing = {}
contenido_esp = {}

for filepath in directorio.glob('**/*.xml'):
    # Parsear el XML
    tree = ET.parse(filepath)
    root = tree.getroot()

    # Namespaces utilizados en los XML
    ns = {
        'dc': 'http://purl.org/dc/elements/1.1/',
        'oai-dc': 'http://www.openarchives.org/OAI/2.0/oai_dc/',
        'xsi': 'http://www.w3.org/2001/XMLSchema-instance',
        'xml': 'http://www.w3.org/XML/1998/namespace'
    }

    # Obtener el nombre del "país"
    pais = filepath.parent.parent.name

    # Inicializar las listas de contenido si no existen
    if pais not in contenido_ing:
        contenido_ing[pais] = []
    if pais not in contenido_esp:
        contenido_esp[pais] = []

    # Extraer título y descripción en inglés
    titulo_ing_element = root.find('.//dc:title[@xml:lang="en"]', ns)
    titulo_ing_element2 = root.find('.//oai-dc:dc/dc:title[@xml:lang="en"]', ns)
    descripcion_ing_element = root.find('.//dc:description[@xml:lang="en"]', ns)

    if descripcion_ing_element is not None:
        if titulo_ing_element is None and titulo_ing_element2 is not None:
            titulo_ing = titulo_ing_element2.text
        elif titulo_ing_element is None:
            titulo_ing = ''
        else:
            titulo_ing = titulo_ing_element.text
        descripcion_ing = descripcion_ing_element.text
        contenido_ing[pais].append(f"{titulo_ing}\n{descripcion_ing}\n******\n")
    else:
        print(f"No se encontraron datos en inglés en el archivo: {filepath}")

    # Extraer título y descripción en español
    titulo_esp_element = root.find('.//dc:title[@xml:lang="es"]', ns)
    titulo_esp_element2 = root.find('.//oai-dc:dc/dc:title[@xml:lang="es"]', ns)
    descripcion_esp_element = root.find('.//dc:description[@xml:lang="es"]', ns)

    if descripcion_esp_element is not None:
        if titulo_esp_element is None and titulo_esp_element2 is not None:
            titulo_esp = titulo_esp_element2.text
        elif titulo_esp_element is None:
            titulo_esp = ''
        else:
            titulo_esp = titulo_esp_element.text
        descripcion_esp = descripcion_esp_element.text
        contenido_esp[pais].append(f"{titulo_esp}\n{descripcion_esp}\n******\n")
    else:
        print(f"No se encontraron datos en español en el archivo: {filepath}")

# Escribir contenidos en los archivos de salida por país
for pais in contenido_ing:
    archivo_ing = directorio_salida / f'{pais}_output_en.txt'
    with open(archivo_ing, 'w', encoding='utf-8') as f:
        f.writelines(contenido_ing[pais])

for pais in contenido_esp:
    archivo_esp = directorio_salida / f'{pais}_output_es.txt'
    with open(archivo_esp, 'w', encoding='utf-8') as f:
        f.writelines(contenido_esp[pais])

print("Extracción completada.")