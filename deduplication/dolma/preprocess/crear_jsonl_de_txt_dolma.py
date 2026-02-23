import os
import json
import gzip

input_file = '/path/to/'
output_dir = '/path/to/PUBMEDCentral_server/dolma'
dataset = "PUBMED"
idioma = 'es'
batch_size = 500000  # Número de archivos por cada JSONL.GZ

os.makedirs(output_dir, exist_ok=True)

def read_txt_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()

lines = read_txt_file(input_file)

for i in range(0, len(lines), batch_size):
    batch_lines = lines[i:i + batch_size]
    data = [{"text": line.strip(), "dataset": dataset} for line in batch_lines]

    # Definir el nombre del archivo de salida
    output_file = os.path.join(output_dir, f'output_{dataset}_{idioma}_{i // batch_size + 1}.jsonl.gz')

    # Escribir los datos en un archivo JSONL.GZ
    with gzip.open(output_file, 'wt', encoding='utf-8') as f:
        for entry in data:
            f.write(json.dumps(entry) + '\n')

    print(f'Archivo {output_file} creado con {len(data)} documentos')


print('Proceso completado.')
