"""Render the Python 0.9.1 C excerpts and the full ceval.c as static HTML."""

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
    # These K&R definitions put each function name in column one.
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


def routine(source, name):
    # Include the return type above the signature and the unindented closing brace.
    lines = source.splitlines(keepends=True)
    signature = next(i for i, line in enumerate(lines) if line.startswith(name + "("))
    end = lines.index("}\n", signature)
    return "".join(lines[signature - 1:end + 1])


def commented_section(source, title, until=None):
    # Include the full opening comment, even when the title follows a ruler.
    start = source.rindex("/*", 0, source.index(title))
    end = source.index(until, start) if until else len(source)
    return source[start:end].rstrip("\n") + "\n"


src = Path(sys.argv[1])
ceval = (src / "ceval.c").read_text()
dictionary = (src / "dictobject.c").read_text()
integers = (src / "intobject.c").read_text()
header = (src / "intobject.h").read_text()
render("site/index.html", "add", routine(ceval, "add"))
render("site/index.html", "dictinsert", routine(dictionary, "dictinsert"))
render("site/index.html", "intobject",
       commented_section(header, "Integer object interface", "extern typeobject Inttype;"))
render("site/index.html", "standard-booleans",
       commented_section(integers, "Standard Booleans", "static object *"))
render("site/index.html", "boolean-macros",
       commented_section(header, "False and True are special intobjects"))
render("site/ceval/index.html", "ceval", ceval)
