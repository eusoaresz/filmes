# operacoes/backup.py  –  Backup em CSV e JSON

import csv
import json
from decimal import Decimal
from rich.prompt import Prompt
from rich import print as rprint
from config import conectar


def _normalizar_json(valor):
    if isinstance(valor, Decimal):
        return float(valor)
    return valor

def backup():
    rprint("\n[bold blue]Backup dos Filmes[/bold blue]")
    formato = Prompt.ask("Formato", choices=["csv", "json"])

    conn = conectar()
    cur  = conn.cursor()
    cur.execute("""
        SELECT f.id, f.titulo, g.nome AS genero, f.ano, f.duracao, f.nota
        FROM filmes f
        JOIN generos g ON g.id = f.id_genero
        ORDER BY f.id
    """)
    rows = cur.fetchall()
    cur.close(); conn.close()

    if not rows:
        rprint("[yellow]Nenhum filme para exportar.[/yellow]")
        return

    campos = ["id", "titulo", "genero", "ano", "duracao", "nota"]

    if formato == "csv":
        caminho = "backup_filmes.csv"
        with open(caminho, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(campos)
            writer.writerows(rows)

    else:
        caminho = "backup_filmes.json"
        dados = [
            {campo: _normalizar_json(valor) for campo, valor in zip(campos, row)}
            for row in rows
        ]
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)

    rprint(f"[green]Backup de {len(rows)} filme(s) salvo em '{caminho}'![/green]")
