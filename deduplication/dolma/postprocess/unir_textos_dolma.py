import json
from pathlib import Path
import os, argparse
import glob
def jsonl_to_txt(jsonl_file, txt_file):
    with open(jsonl_file, 'r', encoding='utf-8') as infile, open(txt_file, 'w', encoding='utf-8') as outfile:
        for line in infile:
            data = json.loads(line.strip())
            if 'text' in data:
                outfile.write(data['text'] + '\n')

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Juntar textos deduplicados.")
    parser.add_argument('-p', '--path', type=str, help='Path del fichero o carpeta de ficheros (si es recursivo)', required=True)
    parser.add_argument('-o', '--output_path', type=str, help='Output path donde guardar el fichero (directorio)', required=True)
    parser.add_argument('-i', '--idioma', type=str, help='Idioma del fichero "en", "es", "eu" u "o" (otro)', required=True)
    parser.add_argument('-d', '--dataset', type=str, help='Nombre del dataset', required=True)
    parser.add_argument('-r', '--recursivo', action='store_true', help='Activar el modo recursivo (todos los json de la carpeta)')
    args = parser.parse_args()

    if args.recursivo and args.path.endswith('.json'):
        print('\nERROR: Si es recursivo tiene que ser el nombre de un directorio\n\n')
        exit(1)
    elif args.idioma not in {"en", "es", "eu", "o"}:
        print('\nERROR: El idioma no es válido. Idiomas posibles: "en", "es", "eu" u "o" (otro)\n\n')
        exit(1)
    elif args.dataset == '':
        print('\nERROR: Pon un nombre de dataset válido\n\n')
        exit(1)

    dataset = args.dataset.replace(' ', '_')
    kont = 0
    if args.recursivo:
        for file in list(Path(args.path).glob("*.json")):
            txt_file = f'{args.output_path}/{dataset}_{args.idioma}_dedup_{kont}.txt'
            kont += 1
            jsonl_to_txt(file, txt_file)
    else:
        txt_file = f'{args.output_path}/{dataset}_{args.idioma}_dedup.txt'
        jsonl_to_txt(args.path, txt_file)
