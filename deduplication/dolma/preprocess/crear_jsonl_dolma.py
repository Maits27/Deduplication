import os
import json
import gzip


batch_size = 500000  # Número de archivos por cada JSONL.GZ
def create_jsonl_dolma(input_dir, output_dir, dataset, idiomas=None, e3c=-1):
    if idiomas is None:
        idiomas = ['es', 'en', 'eu']
    os.makedirs(output_dir, exist_ok=True)

    def read_txt_file(file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()


    # Obtener lista de todos los archivos TXT en el directorio
    for idioma in idiomas:
        input_path = f'{input_dir}/{idioma}'
        txt_files = [f for f in os.listdir(input_path) if f.endswith('.txt')]
        for i in range(0, len(txt_files), batch_size):
            batch_files = txt_files[i:i + batch_size]
            data = []

            for filename in batch_files:
                file_path = os.path.join(input_path, filename)
                text_content = read_txt_file(file_path)
                if e3c!=-1:
                    data.append({"text": text_content, "dataset": dataset, "language": idioma, "layer": e3c})
                else:
                    data.append({"text": text_content, "dataset": dataset, "language": idioma})

            output_file = os.path.join(output_dir, f'output_{dataset}_{idioma}_{i // batch_size + 1}.jsonl.gz')

            # Escribir los datos en un archivo JSONL.GZ
            with gzip.open(output_file, 'wt', encoding='utf-8') as f:
                for entry in data:
                    f.write(json.dumps(entry) + '\n')

            print(f'Archivo {output_file} creado con {len(data)} documentos')

    print('Proceso completado.')

if __name__ == '__main__':
    output_dir = '/path/to/PUBMEDCentral_server/dolma'

    create_jsonl_dolma(
        '/path/to/PUBMEDCentral_server',
        output_dir, "PUBMED", idiomas=['es', 'en'])
    create_jsonl_dolma(
        '/path/to/wikipediaCategorias/textos_limpios',
        output_dir, "Wikipedia", idiomas=['es', 'en', 'eu'])
    create_jsonl_dolma(
        '/path/to/E3C/layer2/textos_limpios',
        output_dir, "E3C", idiomas=['eu'], e3c=2)
    create_jsonl_dolma(
        '/path/to/E3C/layer3/textos_limpios',
        output_dir, "E3C", idiomas=['eu'], e3c=3)