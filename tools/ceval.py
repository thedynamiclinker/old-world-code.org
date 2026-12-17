"""Render the two views of Python 0.9.1's ceval.c as static HTML."""

from html import escape
from itertools import groupby
from pathlib import Path
import re
import sys

from pygments.lexers import CLexer
from pygments.token import Comment, Keyword, Name, Number, String


def color(token):
    kind, text = token
    if text.isspace():
        return None
    if kind in Comment.PreprocFile or kind in String or kind in Number or kind in Name.Builtin:
        return "literal"
    if kind in Comment.Preproc:
        return "directive"
    if kind in Comment:
        return "comment"
    if kind in Keyword:
        return "keyword"
    if kind in Name.Function:
        return "function"


def highlight(source):
    lexer = CLexer(stripnl=False, ensurenl=False)
    # The K&R definitions in ceval.c put each function name in column one.
    lexer.add_filter("highlight", names=re.findall(r"^(\w+)\(", source, re.M))
    for style, group in groupby(lexer.get_tokens(source), color):
        text = escape("".join(value for _, value in group), quote=False)
        yield f'<span class="{style}">{text}</span>' if style else text


def render(page, name, source):
    path = Path(page)
    start = f'<code class="language-c" id="{name}">'
    before, old = path.read_text().split(start)
    _, after = old.split("</code>", 1)
    html = "".join(highlight(source))
    # Protect mixed indentation and trailing whitespace from editor cleanups.
    html = re.sub(r"(?<= )\t|[ \t](?=[ \t]*\n)", lambda m: f"&#{ord(m[0])};", html)
    path.write_text(f"{before}{start}{html}</code>{after}")


source = Path(sys.argv[1]).read_text()
start = source.index("static object *\nadd(v, w)\n")
end = source.index("\n}\n", start) + len("\n}\n")
render("site/index.html", "add", source[start:end])
render("site/ceval/index.html", "ceval", source)
