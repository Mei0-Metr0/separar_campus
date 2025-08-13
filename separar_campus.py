import os
import re
import unicodedata

def sanitize_filename(name):
    """
    Remove caracteres inválidos de um nome de arquivo, tratando casos especiais
    como "CURITIBA (CENTRO)" para virar "CURITIBA_CENTRO".
    """
    nfkd_form = unicodedata.normalize('NFKD', name)
    name = "".join([c for c in nfkd_form if not unicodedata.combining(c)])
    name = name.replace('(', ' ').replace(')', '')
    name = re.sub(r'[^\w\s-]', '', name)
    name = re.sub(r'[-\s]+', '_', name).strip('_')
    
    return name

def separar_csv_por_campus():
    """
    Script principal para ler um CSV, pedir ao usuário as colunas de campus
    e separar o arquivo em múltiplos CSVs, um para cada campus.
    """
    print("--- Ferramenta para Separar CSV por Campus ---")

    input_file_path = input("Por favor, arraste o arquivo CSV para esta janela ou cole o caminho completo e pressione Enter:\n").strip().replace("'", "").replace('"', '')

    if not os.path.exists(input_file_path):
        print(f"\n[ERRO] Arquivo não encontrado no caminho: {input_file_path}")
        return

    header = None
    lines = []
    detected_encoding = None

    try:
        with open(input_file_path, 'r', encoding='utf-8') as f:
            header = f.readline().strip()
            lines = f.readlines()
        detected_encoding = 'utf-8'
        print("\nArquivo lido com sucesso usando a codificação UTF-8.")
    except UnicodeDecodeError:
        try:
            with open(input_file_path, 'r', encoding='iso-8859-1') as f:
                header = f.readline().strip()
                lines = f.readlines()
            detected_encoding = 'iso-8859-1'
            print("\nArquivo lido com sucesso usando a codificação ISO-8859-1 (Europa Ocidental).")
        except Exception as e:
            print(f"\n[ERRO] Não foi possível ler o arquivo. Erro: {e}")
            return

    column_names = header.split(';')
    print("\nAs seguintes colunas foram encontradas no cabeçalho:")
    for i, name in enumerate(column_names):
        print(f"  {i+1}: {name}")

    while True:
        try:
            selection = input("\nDigite os NÚMEROS das colunas que contêm os nomes dos campi, separados por vírgula (ex: 1,2):\n")
            selected_indices = [int(s.strip()) - 1 for s in selection.split(',')]
            
            if all(0 <= index < len(column_names) for index in selected_indices):
                break
            else:
                print("[ERRO] Por favor, insira apenas números válidos da lista acima.")
        except ValueError:
            print("[ERRO] Entrada inválida. Por favor, digite os números separados por vírgula.")

    print(f"\nProcessando... Procurando por campi nas colunas: {[column_names[i] for i in selected_indices]}")

    data_by_campus = {}

    for line in lines:
        line = line.strip()
        if not line:
            continue

        row_data = line.split(';')
        
        found_campi_in_row = set()
        for index in selected_indices:
            if index < len(row_data):
                campus_name = row_data[index].strip().upper()
                if campus_name:
                    found_campi_in_row.add(campus_name)
        
        for campus in found_campi_in_row:
            if campus not in data_by_campus:
                data_by_campus[campus] = []
            data_by_campus[campus].append(line)

    if not data_by_campus:
        print("\nNenhum dado de campus encontrado nas colunas selecionadas. Nenhum arquivo foi gerado.")
        return

    output_directory = os.path.dirname(input_file_path)
    print("\nGerando os seguintes arquivos:")

    for campus_name, campus_lines in data_by_campus.items():
        output_filename = f"{sanitize_filename(campus_name)}.csv"
        output_filepath = os.path.join(output_directory, output_filename)
        
        with open(output_filepath, 'w', encoding=detected_encoding) as f_out:
            f_out.write(header + '\n')
            for campus_line in campus_lines:
                f_out.write(campus_line + '\n')
        
        print(f"  -> Arquivo '{output_filename}' criado com {len(campus_lines)} registros.")

    print("\nProcesso concluído com sucesso!")


if __name__ == '__main__':
    separar_csv_por_campus()