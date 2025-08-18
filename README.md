# Ferramentas CSV

Este repositório contém um conjunto de scripts em Python para automatizar tarefas comuns de manipulação de arquivos CSV, como a remoção de dados sensíveis e a separação de dados por campus.

## Scripts Disponíveis

1.  **`remover_colunas.py`**: Uma ferramenta dedicada a "limpar" um arquivo CSV. Ela identifica colunas com dados pessoais ou sensíveis, permite que o usuário escolha quais remover e salva um novo arquivo sem essas colunas.
2.  **`separar_csv_por_campus_com_remocao.py`**: A versão mais completa. Primeiro, executa o processo de limpeza para remover colunas indesejadas e, em seguida, utiliza os dados já limpos para separar o arquivo em múltiplos CSVs, um para cada campus.
3.  **`separar_csv_por_campus.py` (Original)**: O script original que apenas separa um arquivo CSV por campus, sem a etapa de remoção de colunas.

## Requisitos

-   **Python 3.x**
-   Nenhuma biblioteca externa é necessária. Todos os scripts usam apenas módulos padrão do Python.

## Como Usar

Primeiro, navegue até a pasta onde os scripts foram salvos usando o seu terminal ou prompt de comando.

---

### 1. Ferramenta para Remover Colunas (`remover_colunas.py`)

Use este script quando seu único objetivo for limpar um arquivo CSV de dados sensíveis.

**Execute o script:**
```bash
python remover_colunas.py
```

### Siga as instruções:

1. O programa pedirá para você informar o caminho do arquivo CSV que deseja limpar.

2. Ele irá procurar por colunas que pareçam conter dados sensíveis (CPF, Endereço, etc.) e perguntará se você deseja remover todas as que foram encontradas.

3. Se você responder *NÃO (N)* ou se nenhuma coluna for encontrada automaticamente, o programa oferecerá um modo de seleção manual, onde você poderá digitar os números de quaisquer colunas que deseje remover.

- Pronto! Um novo arquivo com o sufixo _colunas_removidas.csv será criado na mesma pasta, contendo os dados sem as colunas que você removeu.

---

### 2. Ferramenta para Remover Colunas E Separar por Campus (`separar_csv_por_campus_com_remocao.py`)

Use este script para realizar o processo completo de limpeza e separação em uma única execução.

**Execute o script:**
```bash
python separar_csv_por_campus_com_remocao.py
```

### Siga as instruções:

1. Informe o caminho do arquivo CSV principal.

2. *Etapa de Remoção*: O script primeiro realizará o processo de remoção de colunas, exatamente como a ferramenta anterior (com detecção automática e seleção manual).

3. *Etapa de Separação*: Após a limpeza, o script mostrará a lista de colunas restantes. Digite os números das colunas que contêm os nomes dos campi, separados por vírgula (ex: 3,4).

- Pronto! Os arquivos CSV, um para cada campus, serão criados na mesma pasta. Esses arquivos já estarão limpos, sem as colunas que você removeu na primeira etapa.

---

### 3. Ferramenta para Separar por Campus (`separar_csv_por_campus.py`)

Use este script se você não precisa remover colunas e deseja apenas separar o arquivo por campus.

**Execute o script:**
```bash
python separar_csv_por_campus.py
```

### Siga as instruções:

1. O programa pedirá para você informar o caminho do arquivo CSV. Você pode arrastar o arquivo para a janela do terminal ou colar o caminho completo.

2. Em seguida, ele mostrará uma lista numerada de todas as colunas do arquivo. Digite os números das colunas que contêm os nomes dos campi, separados por vírgula (ex: 3,4).


- Pronto! Os arquivos CSV separados serão criados na mesma pasta.