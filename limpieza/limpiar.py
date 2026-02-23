from pathlib import Path
import os
import json
import re
import regex

SPECIAL_INVVISIBLE_CHAR_RE = regex.compile(r'[\p{C} ]')

def sanitize_text(text):
    text = text.split("\n")
    text = "\n".join([SPECIAL_INVVISIBLE_CHAR_RE.sub('', line) for line in text if line.strip()])
    return text

def limpiar_etiqueta_simple(texto, etiqueta):
    texto = texto.replace(f'<{etiqueta}>', '')
    texto = texto.replace(f'</{etiqueta}>', '')
    texto = texto.replace(f'<{etiqueta}/>', '')
    return texto

def eliminar_etiqueta_completa(texto, etiqueta):
    return re.sub(rf'<{etiqueta}[^>]*\/>', '', texto)

def eliminar_etiqueta_compuesta_doble(texto, etiqueta):
    texto = texto.replace(f'<{etiqueta}>', '')
    texto = texto.replace(f'</{etiqueta}>', '')
    return re.sub(rf'<{etiqueta}[^>]+>', '', texto)

def eliminar_etiqueta_y_contenido(texto, etiqueta):
    return re.sub(rf'<{etiqueta}>.*?</{etiqueta}>', '', texto)

def eliminar_comentarios(texto):
    return re.sub(rf'<!--.*?-->', '', texto)

def eliminar_palabra(texto, palabra):
    return texto.replace(palabra, '')

def limpiar_etiquetas(texto):
    etiquetas_simples = ['href', 'body', 'h1', 'h2', 'h3', 'br', 'BR', 'Br', 'small',
                         'nowiki', 'includeonly', 'onlyinclude', 'noinclude', 'gallery',
                         'dfn', 'reflist', 'redacted', 'time', 'score', 'score sound', 'center', 'references', 'ins']

    # <ref name="Stigall_10/2005"></ref>
    # <time>31 July 2007</time>
    # <section end="2023 MPVA season awards" />
    # <templatestyles src="Reflist/styles.css" />
    #<poem style="margin-left:1em; float:left;"> (translation by Edgar Alfred Bowring)</poem>

    # <!-- --> TODO preguntar iker
    # sup y sub (numeros de arriba y abajo) TODO preguntar a iker

    # <mapframe latitude="8.747583065003555" longitude="5.78480153156314" zoom="5" width="265" height="200" text="Approximate location where the boat capsized on the Niger River"></m>
    # <graph>{"version":2,"width":521,"height":223,"data":[{"na....},"strokeWidth":{"value":3}}}}]}</graph>
    # math, chem
    texto = eliminar_comentarios(texto)

    for tag in etiquetas_simples:
        texto = limpiar_etiqueta_simple(texto, tag)

    for tag in ['section', 'templatestyles', 'message']:
        texto = eliminar_etiqueta_completa(texto, tag)

    for tag in ['ref',  'poem', 'strong', 'html', 'div', 'span', 'p', 'mapframe', 'ul', 'li', 'd', ]:
        texto = eliminar_etiqueta_compuesta_doble(texto, tag)

    for tag in ['graph']:
        texto = eliminar_etiqueta_y_contenido(texto, tag)

    for palabra in ['<wbr />']:
        texto = eliminar_palabra(texto, palabra)

    texto = sanitize_text(texto)

    return texto

def limpiar_texto(init):
    initPath = Path(init)

    for txt_path in list(initPath.glob('**/*.txt')):

        output_dir = txt_path.parent / "textos_limpios"
        output_dir.mkdir(exist_ok=True)

        file_name = txt_path.stem
        nuevo_nombre = f'limpio_{file_name}.txt'
        nuevo_path = output_dir / nuevo_nombre

        with open(txt_path, "r", encoding="utf-8") as f:
            texto = f.read()
            texto = limpiar_etiquetas(texto)

        with open(nuevo_path, "w", encoding="utf-8") as f:
            f.write(texto)


if __name__ == '__main__':
    print('E3C')
    limpiar_texto('/path/to/E3C')
    print('Wikipedia')
    limpiar_texto('/path/to/wikipediaCategorias/output')
    print('PUBMEDCentral')
    for i in range(0, 10):
        limpiar_texto(f'/path/to/PUBMEDCentral/commercial_use/txt_idiomas_PMC00{i}')
    limpiar_texto('/path/to/PUBMEDCentral/commercial_use/txt_idiomas_PMC010')
    limpiar_texto('/path/to/PUBMEDCentral/commercial_use/txt_idiomas_PMC011')