"""Build site/eval.html from evals/eval_set.md, so the page and the file always match."""
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
lines = (ROOT / "evals/eval_set.md").read_text(encoding="utf-8").splitlines()

intro = [l for l in lines if l and not l.startswith(("#", "|"))]
rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines if l.startswith("|")]
head, body = rows[0], rows[2:]  # rows[1] is the Markdown separator
for row in body:
    if len(row) != len(head):
        raise SystemExit(f"Row {row[0]} has {len(row)} cells, expected {len(head)}")


def cells(tag, values):
    return "".join(f"<{tag}>{html.escape(v)}</{tag}>" for v in values)


page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Eval set: Airtel internet support agent</title>
<link rel="stylesheet" href="style.css">
<style>main{{max-width:1240px}}table{{font-size:15px;min-width:1000px;margin-top:28px}}td{{vertical-align:top}}</style>
</head>
<body>
<main>
<h1>Eval set: Airtel internet support agent</h1>
<p class="lead">{html.escape(" ".join(intro))}</p>
<div class="wrap"><table>
<thead><tr>{cells("th", [h.capitalize() for h in head])}</tr></thead>
<tbody>
{chr(10).join(f"<tr>{cells('td', r)}</tr>" for r in body)}
</tbody>
</table></div>
<footer><a href="deck.html">Pitch deck</a> · <a href="./">Call the agent</a></footer>
</main>
</body>
</html>
"""
(ROOT / "site/eval.html").write_text(page, encoding="utf-8")
print(f"site/eval.html: {len(body)} rows")
