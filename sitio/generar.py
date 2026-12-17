"""Build the public page and, optionally, an offline edition outside docs/."""

from pathlib import Path
from html import escape as esc
import argparse, re, json, base64, markdown

src = Path(__file__).resolve().parent
root = src.parent
ep = root / "fundamentos/01-shebang"
cfg = json.loads((src / "config.json").read_text())
assert not cfg["github"] or re.fullmatch(r"[\w-]+/[\w.-]+", cfg["github"])
assert not cfg["youtube_id"] or re.fullmatch(r"[\w-]{11}", cfg["youtube_id"])


def data(raw, kind="text/plain"):
    return f"data:{kind};base64," + base64.b64encode(raw).decode()


files = [
    "sin-shebang/myscript.sh",
    "con-shebang/myscript.sh",
    "echo.sh",
    "tiempo.sh",
    "mac.sh",
    "portable.sh",
    "zshrc.example",
]


def download(file, label):
    assert file in files
    name = file.replace("/", "-")
    return f'<a download="{name}" title="Descargar {name}" aria-label="Descargar {name}" href="{data((ep/file).read_bytes())}">{label}</a>'


def seconds(mmss):
    m, s = mmss.split(":")
    return int(m) * 60 + int(s)


def timestamp(t):
    return f'<button class="stamp" data-at="{seconds(t)}" type="button">{t}</button>'


def markup(body):
    value = markdown.markdown(body, extensions=["tables", "fenced_code"])
    value = re.sub(
        r'<a href="([^"]+)">([^<]+)</a>',
        lambda m: download(*m.groups()) if m[1] in files else m[0],
        value,
    )
    value = re.sub(
        r"<pre><code(.*?)>(.*?)</code></pre>",
        r'<div class="snippet"><button class="copy">Copiar</button><pre><code\1>\2</code></pre></div>',
        value,
        flags=re.S,
    )
    return (
        value.replace('href="comandos.md"', 'href="#comandos"')
        .replace("<table>", '<div class="table"><table>')
        .replace("</table>", "</table></div>")
    )


def part(ident, title, body, time=""):
    return f'<section id="{ident}" data-title="{esc(title)}"><h2>{timestamp(time) if time else ""}{esc(title)}</h2>{body}</section>'


def article(name, key):
    pieces = (ep / name).read_text().split("\n## ")[1:]
    out = ""
    for i, p in enumerate(pieces):
        head, body = p.split("\n", 1)
        tm, sep, title = head.partition(" · ")
        out += part(
            key + "-" + str(i + 1),
            title if sep else head,
            markup(body.strip()),
            tm if sep else "",
        )
    return out


def paragraphs(lines):
    paragraph = []
    for sentence in re.split(r'(?<=[.!?]) +', " ".join(lines)):
        paragraph.append(sentence)
        if len(" ".join(paragraph)) >= 240:
            yield f'<p class="cue">{esc(" ".join(paragraph))}</p>'
            paragraph.clear()
    if paragraph:
        yield f'<p class="cue">{esc(" ".join(paragraph))}</p>'


def transcript():
    caps = [s.split(" ", 1) for s in (src / "capitulos.txt").read_text().splitlines()]
    rows = [[] for _ in caps]
    cues = (src / "shebang.srt").read_text().strip().split("\n\n")
    for cue in cues:
        n, span, *lines = cue.splitlines()
        ts = span[3:8]
        i = max(j for j, c in enumerate(caps) if seconds(c[0]) <= seconds(ts))
        rows[i].append(" ".join(lines))
    assert sum(map(len, rows)) == 226 and all(rows)
    return "".join(
        part(f"texto-{i+1}", cap[1], "".join(paragraphs(rows[i])))
        for i, cap in enumerate(caps)
    )


def build(video=""):
    html = (src / "pagina.html").read_text()
    vtt = "WEBVTT\n\n" + re.sub(
        r"(\d\d:\d\d:\d\d),", r"\1.", (src / "shebang.srt").read_text()
    )
    credits = "".join("<li>" + esc(row) + "</li>" for row in cfg["creditos"])
    items = {
        "logo": (src / "logo.svg").read_text(),
        "guia": article("README.md", "guia"),
        "comandos": article("comandos.md", "cmd"),
        "texto": transcript(),
        "creditos": credits,
        "github": cfg["github"],
        "yt": cfg["youtube_id"],
        "video": esc(video),
        "vtt": data(vtt.encode(), "text/vtt") if video else "",
        "css": (src / "estilo.css").read_text(),
        "js": (src / "pagina.js").read_text(),
    }
    for key, value in items.items():
        html = html.replace("@@" + key + "@@", value)
    assert "@@" not in html
    return html


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, default=root / "docs")
parser.add_argument("--local", action="store_true")
args = parser.parse_args()
args.output.mkdir(parents=True, exist_ok=True)
(args.output / "index.html").write_text(build())
if args.local:
    dest = root.parent / "Lanzamiento"
    dest.mkdir(exist_ok=True)
    (dest / "Shebang.html").write_text(
        build("../Shebang-T2/Release/Fundamentos%20-%20Shebang.mp4")
    )
