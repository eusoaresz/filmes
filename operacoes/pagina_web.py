from rich import print as rprint
from config import conectar

def pagina_web():
    conn = conectar()
    cur  = conn.cursor()
    cur.execute("""
        SELECT f.id, f.titulo, g.nome, f.ano, f.duracao, f.nota
        FROM filmes f
        JOIN generos g ON g.id = f.id_genero
        ORDER BY f.nota DESC
    """)
    rows = cur.fetchall()
    cur.close(); conn.close()

    linhas_tabela = ""
    for row in rows:
        nota = float(row[5])
        cor  = "#27ae60" if nota >= 8 else ("#f39c12" if nota >= 6 else "#e74c3c")
        linhas_tabela += f"""
        <tr>
          <td>{row[0]}</td>
          <td><strong>{row[1]}</strong></td>
          <td>{row[2]}</td>
          <td>{row[3]}</td>
          <td>{row[4]} min</td>
          <td style="color:{cor}; font-weight:bold;">{row[5]}</td>
        </tr>"""

    html = f"""<!DOCTYPE html>
<html lang="pt-br">
<head>
  <meta charset="UTF-8">
  <title>Catálogo de Filmes</title>
  <style>
    body  {{ font-family: Arial, sans-serif; background:#1a1a2e; color:#eee; padding:30px; }}
    h1    {{ text-align:center; color:#e94560; }}
    table {{ width:100%; border-collapse:collapse; margin-top:20px; }}
    th    {{ background:#16213e; color:#0f3460; padding:12px; color:#e94560; }}
    td    {{ padding:10px; border-bottom:1px solid #333; text-align:center; }}
    tr:hover {{ background:#16213e; }}
    .badge {{ display:inline-block; background:#0f3460; padding:3px 10px;
              border-radius:12px; font-size:.85em; }}
  </style>
</head>
<body>
  <h1>🎬 Catálogo de Filmes</h1>
  <p style="text-align:center;color:#aaa;">Total: {len(rows)} filme(s) cadastrado(s)</p>
  <table>
    <thead>
      <tr>
        <th>ID</th><th>Título</th><th>Gênero</th>
        <th>Ano</th><th>Duração</th><th>Nota</th>
      </tr>
    </thead>
    <tbody>{linhas_tabela}
    </tbody>
  </table>
</body>
</html>"""

    caminho = "filmes.html"
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(html)
    rprint(f"[green]Página salva em '{caminho}' — abra no navegador![/green]")
