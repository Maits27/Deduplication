from pathlib import Path
import xml.etree.ElementTree as ET



for idioma in ['en', 'es']:
    # Directorio que contiene los archivos XML
    directorio = Path(f'/path/to/datos_raw/EMEA_{idioma}/raw/{idioma}')

    # Crear el directorio de salida si no existe
    directorio_salida = Path(f'/path/to/datos_raw/txt_raw/EMEA/{idioma}')
    directorio_salida.mkdir(exist_ok=True)

    # Recorrer todos los archivos XML en el directorio
    for filepath in directorio.glob('**/*.xml'):
        # Parsear el XML
        tree = ET.parse(filepath)
        root = tree.getroot()

        # Extraer todas las etiquetas <s>
        sentencias = root.findall('.//s')

        # Nombre del archivo de salida basado en el nombre del archivo XML original
        archivo_salida = directorio_salida / f"{filepath.stem}.txt"

        # Escribir todas las sentencias en el archivo de salida
        with open(archivo_salida, 'w', encoding='utf-8') as f:
            for s in sentencias:
                f.write(s.text + '\n')

    print("Extracción completada.")
