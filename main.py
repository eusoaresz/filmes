from rich.console import Console
from rich.panel import Panel
from rich import print as rprint
from psycopg2 import OperationalError

from config import criar_tabelas
from operacoes.incluir   import incluir
from operacoes.listar    import listar
from operacoes.alterar   import alterar
from operacoes.excluir   import excluir
from operacoes.pesquisar import pesquisar
from operacoes.grafico   import grafico
from operacoes.pagina_web import pagina_web
from operacoes.backup    import backup

# ── Gêneros (tabela auxiliar) ─────────────────────
from generos.crud import (
    incluir_genero, listar_generos,
    alterar_genero, excluir_genero
)

console = Console()

# ─────────────────────────────────────────────────────
def menu_generos():
    """Sub-menu 1: CRUD de gêneros (tabela auxiliar)."""
    opcoes = """
[cyan]1.[/cyan] Incluir gênero
[cyan]2.[/cyan] Listar gêneros
[cyan]3.[/cyan] Alterar gênero
[cyan]4.[/cyan] Excluir gênero
[cyan]0.[/cyan] Voltar
"""
    while True:
        console.clear()
        console.print(Panel.fit(opcoes, title="[bold yellow]Gêneros[/bold yellow]"))
        op = input("Opção: ").strip()
        if   op == "1": incluir_genero()
        elif op == "2": listar_generos()
        elif op == "3": alterar_genero()
        elif op == "4": excluir_genero()
        elif op == "0": break
        else: rprint("[red]Opção inválida[/red]")
        input("\nPressione Enter para continuar...")

# ─────────────────────────────────────────────────────
MENU_PRINCIPAL = """
[cyan]1.[/cyan] Gerenciar Gêneros        (tabela auxiliar)
[cyan]2.[/cyan] Incluir Filme
[cyan]3.[/cyan] Listar Filmes
[cyan]4.[/cyan] Alterar Filme
[cyan]5.[/cyan] Excluir Filme
[cyan]6.[/cyan] Pesquisa Avançada        (gênero + nota + ano)
[cyan]7.[/cyan] Gráfico por Gênero       (média de notas)
[cyan]8.[/cyan] Gerar Página Web         (filmes.html)
[cyan]9.[/cyan] Backup dos Dados         (CSV ou JSON)
[cyan]0.[/cyan] Sair
"""

def main():
    try:
        criar_tabelas()
    except OperationalError:
        rprint(
            "[red]Não foi possível conectar ao PostgreSQL.[/red]\n"
            "Verifique se o servidor está em execução em localhost:5432 e se os dados em config.py estão corretos."
        )
        return

    while True:
        console.clear()
        console.print(
            Panel.fit(MENU_PRINCIPAL, title="[bold magenta]🎬 Sistema de Filmes[/bold magenta]")
        )
        op = input("Opção: ").strip()

        if   op == "1": menu_generos()
        elif op == "2": incluir()
        elif op == "3": listar()
        elif op == "4": alterar()
        elif op == "5": excluir()
        elif op == "6": pesquisar()
        elif op == "7": grafico()
        elif op == "8": pagina_web()
        elif op == "9": backup()
        elif op == "0":
            rprint("[bold cyan]Programa encerrado. Até logo![/bold cyan]")
            break
        else:
            rprint("[red]Opção inválida[/red]")

        if op != "0":
            input("\nPressione Enter para continuar...")

if __name__ == "__main__":
    main()
