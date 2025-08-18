# Ferramentas de Manipulação de CSV

Este projeto é uma aplicação de terminal (TUI - Text-User Interface) com um menu interativo, construída em Python, para automatizar tarefas comuns de manipulação de arquivos CSV. A ferramenta consolida várias funcionalidades em uma interface amigável e fácil de usar.

## Funcionalidades

A aplicação oferece um menu principal com as seguintes opções:

1.  **Apenas Remover Colunas Sensíveis**: Lê um arquivo CSV, permite ao usuário remover colunas com dados sensíveis (de forma automática ou manual) e salva o resultado em um novo arquivo.
2.  **Remover Colunas E Separar por Campus**: Um fluxo de trabalho completo que primeiro limpa o CSV removendo colunas e, em seguida, separa os dados já limpos em múltiplos arquivos, um para cada campus.
3.  **Apenas Separar por Campus (Versão Original)**: Executa a tarefa original de separar um CSV por campus sem a etapa de limpeza de dados.

## Requisitos

-   **Python 3.x**
-   Bibliotecas Externas:
    - `rich`: Para a criação de painéis e textos estilizados na interface.
    - `questionary`: Para a criação dos menus interativos.

## Instalação e Configuração

Para rodar esta aplicação, você precisa configurar um ambiente virtual e instalar as dependências. Siga os passos abaixo:

---

### 1. Clone ou Baixe o Repositório

Primeiro, obtenha os arquivos do projeto. Se você tem Git, pode clonar o repositório:

```bash
git clone <URL_DO_SEU_REPOSITORIO>
cd <NOME_DA_PASTA_DO_PROJETO>
```
---

### 2. Crie e Ative o Ambiente Virtual (`venv`)

É uma boa prática usar um ambiente virtual para isolar as dependências do projeto. Na pasta principal do projeto, execute:

```bash
python -m venv .venv
```

Em seguida, ative o ambiente. O comando varia conforme o seu sistema operacional:

- No Windows (PowerShell ou CMD):
```bash
.venv\Scripts\activate
```

- No macOS ou Linux:
```bash
source .venv/bin/activate
```

O nome (.venv) aparecerá no início do seu prompt do terminal, indicando que o ambiente está ativo.

---

### 3. Instale as Dependências

Com o ambiente ativo, instale todas as bibliotecas necessárias usando o arquivo `requirements.txt`:

```bash
pip install -r requirements.txt
```


## Como Usar

Com o ambiente configurado e as dependências instaladas, usar a ferramenta é muito simples.

1. Ative o Ambiente Virtual (se não estiver ativo)

```bash
.venv\Scripts\activate
```

2. Execute a Aplicação Principal

```bash
python main.py
```

3. Siga as Instruções na Tela

- O menu principal aparecerá. Use as setas do teclado para navegar entre as opções e pressione `Enter` para selecionar.
- Cada opção irá guiá-lo através dos passos necessários, como selecionar arquivos e colunas.
- Para sair da aplicação, escolha a opção **"Sair"** no menu.


## Estrutura dos Arquivos

- `main.py`: O ponto de entrada da aplicação. Contém o código da interface de menu que chama as outras funcionalidades.
- `remover_colunas.py`: Módulo com a lógica para remover colunas de um CSV.
- `separar_csv_por_campus_com_remocao.py`: Módulo que combina a remoção e a separação.
- `separar_campus.py`: Módulo com a lógica original para apenas separar por campus.
- `requirements.txt`: Lista as dependências do projeto para fácil instalação.
- `.gitignore`: Configurado para ignorar a pasta do ambiente virtual (.venv), que não deve ser versionada.