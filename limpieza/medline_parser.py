from pathlib import Path
import xml.etree.ElementTree as ET

directorio = Path('path/to/datos_raw/medline/dublin_core-IBECS')

# Archivos de salida
archivo_ing = 'output_eng.txt'
archivo_esp = 'output_esp.txt'

contenido_ing = []
contenido_esp = []

for filepath in directorio.glob('**/*.xml'):
    # Parsear el XML
    tree = ET.parse(filepath)
    root = tree.getroot()

    # Namespaces utilizados en los XML
    ns = {'ns': 'http://example.org/myapp/',
          'dc': 'http://purl.org/dc/elements/1.1/',
          'xml': 'http://www.w3.org/XML/1998/namespace'
          }
    titulo_ing_element = root.find('.//dc:title[@xml:lang="en"]', ns)
    descripcion_ing_element = root.find('.//dc:description[@xml:lang="en"]', ns)

    if descripcion_ing_element is not None:
        if titulo_ing_element is not None:
            titulo_ing = titulo_ing_element.text
        else:
            titulo_ing = ''

        descripcion_ing = descripcion_ing_element.text
        contenido_ing.append(f"{titulo_ing}\n{descripcion_ing}\n******\n")
    else:
        print(f"No se encontraron datos en inglés en el archivo: {filepath}")

    # Extraer título y descripción en español
    titulo_esp_element = root.find('.//dc:title[@xml:lang="es"]', ns)
    descripcion_esp_element = root.find('.//dc:description[@xml:lang="es"]', ns)

    if descripcion_esp_element is not None:
        if titulo_esp_element is not None:
            titulo_esp = titulo_esp_element.text
        else:
            titulo_esp = ''
        descripcion_esp = descripcion_esp_element.text
        contenido_esp.append(f"{titulo_esp}\n{descripcion_esp}\n******\n")
    else:
        print(f"No se encontraron datos en español en el archivo: {filepath}")

# Escribir contenidos en inglés al archivo de salida
with open(archivo_ing, 'w', encoding='utf-8') as f:
    f.writelines(contenido_ing)

# Escribir contenidos en español al archivo de salida
with open(archivo_esp, 'w', encoding='utf-8') as f:
    f.writelines(contenido_esp)

print("Extracción completada.")