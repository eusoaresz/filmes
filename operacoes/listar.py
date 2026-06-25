from rich.table import Table
from rich.console import Console
from config import conectar

console = Console()

def listar():
    conn = conectar()
    cur  = conn.cursor()
    cur.execute("""
        SELECT f.id, f.titulo, g.nome AS genero, f.ano, f.duracao, f.nota
        FROM filmes f
        JOIN generos g ON g.id = f.id_genero
        ORDER BY f.titulo
    """)
    rows = cur.fetchall()
    cur.close(); conn.close()

    tabela = Table(title="Filmes Cadastrados")
    tabela.add_column("ID",       style="cyan",    justify="center")
    tabela.add_column("Título",   style="magenta")
    tabela.add_column("Gênero",   style="yellow")
    tabela.add_column("Ano",      justify="center")
    tabela.add_column("Duração",  justify="center")
    tabela.add_column("Nota",     justify="center", style="green")

    for row in rows:
        tabela.add_row(
            str(row[0]), row[1], row[2],
            str(row[3]), f"{row[4]} min", str(row[5])
        )
    console.print(tabela)
