import questionary
from rich.console import Console
from rich.panel import Panel
import os

from remover_colunas import main as executar_remocao
from separar_csv_por_campus_com_remocao import separar_csv_por_campus as executar_remocao_e_separacao
from separar_campus import separar_csv_por_campus as executar_separacao_original

console = Console()

def limpar_tela():
    """Limpa a tela do terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_menu():
    """Exibe o menu principal e retorna a escolha do usuário."""
    limpar_tela()
    
    console.print(
        Panel(
            "[bold cyan]Ferramentas de Manipulação de CSV[/bold cyan]\n\nSelecione uma opção para começar.",
            title="[bold green]Menu Principal[/bold green]",
            border_style="blue"
        )
    )

    escolha = questionary.select(
        "O que você gostaria de fazer?",
        choices=[
            '1. Apenas Remover Colunas Sensíveis de um CSV',
            '2. Remover Colunas E Separar por Campus',
            '3. Apenas Separar por Campus',
            'Sair'
        ]
    ).ask()

    return escolha

def main():
    """Loop principal da aplicação."""
    while True:
        escolha = mostrar_menu()

        if escolha is None or escolha == 'Sair':
            console.print("\n[bold yellow]Saindo da aplicação. Até logo![/bold yellow]")
            break
        
        elif escolha.startswith('1.'):
            limpar_tela()
            console.print(Panel("[bold cyan]Modo: Remover Colunas[/bold cyan]", border_style="green"))
            try:
                executar_remocao()
            except Exception as e:
                console.print(f"[bold red]Ocorreu um erro inesperado: {e}[/bold red]")
            
        elif escolha.startswith('2.'):
            limpar_tela()
            console.print(Panel("[bold cyan]Modo: Remover Colunas e Separar por Campus[/bold cyan]", border_style="green"))
            try:
                executar_remocao_e_separacao()
            except Exception as e:
                console.print(f"[bold red]Ocorreu um erro inesperado: {e}[/bold red]")

        elif escolha.startswith('3.'):
            limpar_tela()
            console.print(Panel("[bold cyan]Modo: Separar por Campus (Original)[/bold cyan]", border_style="green"))
            try:
                executar_separacao_original()
            except Exception as e:
                console.print(f"[bold red]Ocorreu um erro inesperado: {e}[/bold red]")

        console.print("\n[italic blue]Pressione Enter para voltar ao menu principal...[/italic blue]")
        input()


if __name__ == "__main__":
    main()