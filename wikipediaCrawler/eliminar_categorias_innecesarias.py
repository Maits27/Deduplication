
def eliminar_categorias(archivo, palabras_a_eliminar):
    with open(archivo, 'r', encoding='utf-8') as f:
        lineas = f.readlines()
    lineas_filtradas = [linea for linea in lineas if not any(palabra in linea for palabra in palabras_a_eliminar)]
    with open(archivo, 'w', encoding='utf-8') as f:
        f.writelines(lineas_filtradas)


def lineas_a_set(archivo):
    lineas_unicas = set()
    with open(archivo, 'r', encoding='utf-8') as f:
        for linea in f:
            linea = linea.strip()
            lineas_unicas.add(linea)
    return lineas_unicas


if __name__ == '__main__':
    carpeta = '/path/to/wikipediaCategorias/categorias'
    for idioma in ['es']:
        categorias_eliminar = lineas_a_set(f'{carpeta}/fallecidos_{idioma}.txt')
        archivo = f'{carpeta}/categorias_medicina_{idioma}_04.txt'
        eliminar_categorias(archivo, categorias_eliminar)
