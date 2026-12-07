from pygments.lexer import RegexLexer
from pygments.token import *

class BigsLexer(RegexLexer):
    name = "bigs"
    aliases = ["bigs"]
    filenames = ["*.bigs"]

    tokens = {
        "root": [
            (r"\s+", Text),
            (r"^//.*$", Comment.Single),
            (r"\b(^\s*if|inline)\b", Keyword),
            (r"\b((key|mouse)(up|down|release|press)|log(?:err)?|quit)\b", Keyword.Function),
            (r"\b\d+(\.\d+)?\b", Number),
            (r"[+\-*/^=<>!]+", Operator),
            (r"[A-Za-z_][A-Za-z0-9_]*", Name),
            (r".", Text),
        ]
    }


def setup(app):
    app.add_lexer("bigs", BigsLexer)
    return {"version": "1.0", "parallel_read_safe": True}