# Ferramenta para Separar CSV por Campus

Script em Python para automatizar a separação de um arquivo CSV de candidatos (ou outros dados) em múltiplos arquivos, um para cada campus.

## Requisitos

-   **Python 3.x**
-   Nenhuma biblioteca externa é necessária. O script usa apenas módulos padrão do Python.


1.  **Navegue até a pasta onde está o script:**

2.  **Execute o script:** Digite o seguinte comando e pressione `Enter`:
    ```bash
    python separar_campus.py
    ```

3.  **Siga as instruções:**
    -   O programa pedirá para você informar o caminho do arquivo CSV. Você pode arrastar o arquivo para a janela do terminal ou colar o nome dele (ex: `candidatos_geral.csv`).
    -   Em seguida, ele mostrará uma lista numerada das colunas. Digite os números das colunas que contêm os nomes dos campi, separados por vírgula (ex: `3,4`).

6.  **Pronto!** Os arquivos CSV separados serão criados na mesma pasta.