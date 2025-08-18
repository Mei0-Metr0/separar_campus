import os
import re
import unicodedata

COLUNAS_SENSIVEIS_PADRAO = [
    'cpf', 'datanascimento', 'cota', 'raca', 'localprova', 'deficiente', 
    'tipodedeficiencia', 'adaptacaosolicitada', 'isento', 'pagou', 
    'datapagamento', 'sequencial', 'turma', 'datainscricao', 'horainscricao', 
    'datadeatualizacao', 'endereco', 'telefone', 'fone', 'email'
]

def sanitize_filename(name):
    """Remove caracteres inválidos de um nome de arquivo."""
    nfkd_form = unicodedata.normalize('NFKD', name)
    name = "".join([c for c in nfkd_form if not unicodedata.combining(c)])
    name = name.replace('(', ' ').replace(')', '')
    name = re.sub(r'[^\w\s-]', '', name)
    name = re.sub(r'[-\s]+', '_', name).strip('_')
    return name

def normalize_text(text):
    """Normaliza o texto para uma comparação flexível (lowercase, sem acentos)."""
    nfkd_form = unicodedata.normalize('NFKD', text.lower())
    return "".join([c for c in nfkd_form if not unicodedata.combining(c) and c.isalnum()])

def ler_csv(file_path):
    """Lê um arquivo CSV tentando as codificações mais comuns (UTF-8 e ISO-8859-1)."""
    header_line = None
    lines = []
    detected_encoding = None
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            header_line = f.readline().strip()
            lines = f.readlines()
        detected_encoding = 'utf-8'
        print("\nArquivo lido com sucesso usando a codificação UTF-8.")
    except UnicodeDecodeError:
        try:
            with open(file_path, 'r', encoding='iso-8859-1') as f:
                header_line = f.readline().strip()
                lines = f.readlines()
            detected_encoding = 'iso-8859-1'
            print("\nArquivo lido com sucesso usando a codificação ISO-8859-1 (Europa Ocidental).")
        except Exception as e:
            print(f"\n[ERRO] Não foi possível ler o arquivo. Erro: {e}")
            return None, None, None
    return header_line, lines, detected_encoding

def remover_colunas_interativo(header, lines):
    """Função para identificar e permitir a remoção de colunas."""
    column_names = header.split(';')
    indices_para_remover = set()

    colunas_identificadas = []
    indices_identificados = []
    for i, name in enumerate(column_names):
        normalized_name = normalize_text(name)
        for termo_sensivel in COLUNAS_SENSIVEIS_PADRAO:
            if termo_sensivel in normalized_name:
                colunas_identificadas.append(name)
                indices_identificados.append(i)
                break
    
    if colunas_identificadas:
        print("\n--- Remoção de Colunas Sensíveis ---")
        print("As seguintes colunas foram identificadas como potencialmente sensíveis:")
        for name in colunas_identificadas:
            print(f"  - {name}")
        
        while True:
            resposta = input("Deseja remover todas elas? (S/N): ").strip().upper()
            if resposta in ['S', 'N']:
                break
            print("[ERRO] Resposta inválida. Por favor, digite 'S' para Sim ou 'N' para Não.")
        
        if resposta == 'S':
            indices_para_remover.update(indices_identificados)
        else:
            resposta = 'M' 
    else:
        print("\nNenhuma coluna sensível padrão foi encontrada automaticamente.")
        while True:
            resposta = input("Deseja selecionar manualmente as colunas para remover? (S/N): ").strip().upper()
            if resposta in ['S', 'N']:
                break
            print("[ERRO] Resposta inválida. Por favor, digite 'S' para Sim ou 'N' para Não.")
        if resposta == 'S':
            resposta = 'M'
        else:
            return header, lines

    if resposta == 'M':
        print("\nSelecione as colunas para remover:")
        for i, name in enumerate(column_names):
            print(f"  {i+1}: {name}")
        
        while True:
            try:
                selection = input("\nDigite os NÚMEROS das colunas que deseja REMOVER, separados por vírgula (ex: 1,3,5):\n")
                if not selection:
                    break
                selected_indices = [int(s.strip()) - 1 for s in selection.split(',')]
                
                if all(0 <= index < len(column_names) for index in selected_indices):
                    indices_para_remover.update(selected_indices)
                    break
                else:
                    print("[ERRO] Por favor, insira apenas números válidos da lista acima.")
            except ValueError:
                print("[ERRO] Entrada inválida. Por favor, digite os números separados por vírgula.")

    if not indices_para_remover:
        print("\nNenhuma coluna selecionada para remoção.")
        return header, lines

    indices_para_manter = [i for i in range(len(column_names)) if i not in indices_para_remover]
    
    novo_header_lista = [column_names[i] for i in indices_para_manter]
    novo_header = ';'.join(novo_header_lista)
    
    novas_linhas = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        row_data = line.split(';')
        nova_linha_lista = [row_data[i] for i in indices_para_manter if i < len(row_data)]
        novas_linhas.append(';'.join(nova_linha_lista))

    print("\nAs seguintes colunas foram removidas:")
    for i in sorted(list(indices_para_remover)):
        print(f"  - {column_names[i]}")

    return novo_header, [l + '\n' for l in novas_linhas]

def separar_csv_por_campus():
    """Script principal para remover colunas e depois separar por campus."""
    print("--- Ferramenta para Separar CSV por Campus (com Remoção de Colunas) ---")

    input_file_path = input("Por favor, arraste o arquivo CSV para esta janela ou cole o caminho completo e pressione Enter:\n").strip().replace("'", "").replace('"', '')

    if not os.path.exists(input_file_path):
        print(f"\n[ERRO] Arquivo não encontrado no caminho: {input_file_path}")
        return

    header, lines, detected_encoding = ler_csv(input_file_path)
    if not header:
        return

    header, lines = remover_colunas_interativo(header, lines)

    column_names = header.split(';')
    print("\n--- Separação por Campus ---")
    print("As seguintes colunas (já filtradas) foram encontradas no cabeçalho:")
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