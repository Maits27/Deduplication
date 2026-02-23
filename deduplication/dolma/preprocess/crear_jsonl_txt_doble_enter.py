import os
import json
import gzip

batch_size = 500000  # Número de archivos por cada JSONL.GZ

def create_jsonl_dolma(input_file, output_dir, dataset, idioma, e3c=-1):
    os.makedirs(output_dir, exist_ok=True)

    def read_txt_file(file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()

    # Leer el contenido del archivo de entrada
    file_content = read_txt_file(input_file)

    # Separar los textos por doble salto de línea
    documents = file_content.split('\n\n')

    for i in range(0, len(documents), batch_size):
        batch_documents = documents[i:i + batch_size]
        data = [{"text": doc.strip(), "dataset": dataset, "language":idioma} for doc in batch_documents]

        # Definir el nombre del archivo de salida
        output_file = os.path.join(output_dir, f'output_{dataset}_{idioma}_{i // batch_size + 1}.jsonl.gz')

        # Escribir los datos en un archivo JSONL.GZ
        with gzip.open(output_file, 'wt', encoding='utf-8') as f:
            for entry in data:
                f.write(json.dumps(entry) + '\n')

        print(f'Archivo {output_file} creado con {len(data)} documentos')

    print('Proceso completado.')


if __name__ == '__main__':
    output_dir = '/path/to/documents'
    create_jsonl_dolma(
        '/path/to/CoWeSe.txt',
                output_dir, "Medical_crawler", 'es')