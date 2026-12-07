from pygments.lexer import RegexLexer, bygroups
from pygments.token import *

class BigsLexer(RegexLexer):
    name = "bigs"
    aliases = ["bigs"]
    filenames = ["*.bigs"]

    tokens = {
        "root": [
            (r"\s+", Text),
            (r"^//.*$", Comment.Single),
            (r"(?i)\b(^\s*if|inline|set)\b", Keyword),
            (r"^\s*--(properties|start|update|end)", Keyword.Namespace),
            (r"(?i)\b(quit|(move|rot|size)[XYZ]?|exposed|hidden)\b", Name.Function),
            (r"\b\d+(\.\d+)?\b", Number),
            (r"(?i)(key(?:up|down|release|press))(\s+)([a-z]|leftshift|rightshift|leftcontrol|rightcontrol|escape|space|backspace|enter|leftalt|rightalt|leftsuper|rightsuper|zero|one|two|three|four|five|six|seven|eight|nine|semicolon|equal|apostrophe|comma|minus|slash|tab|insert|delete|right|left|up|down|pageup|pagedown|home|end|capslock|scrolllock|numlock|printscreen|pause|f1|f2|f3|f4|f5|f6|f7|f8|f9|f10|f11|f12|keyboardmenu|leftbracket|rightbracket|backslash|grave|kp0|kp1|kp2|kp3|kp4|kp5|kp6|kp7|kp8|kp9|kpdecimal|kpdivide|kpmultiply|kpsubtract|kpadd|kpenter|kpequal|back|menu|volumeup|volumedown)", bygroups(Name.Function, Text, Keyword.Class)),
            (r"(?i)\b(log(?:warn|err)?)\b([ \t])*((?:(?!&&).)*)", bygroups(Name.Function, Text, String)),
            (r"(@(?:fps|br|[ws](Width|Height|Size)|wPos[XY]?|mouse(Pos|Delta)[XY]?|dt|(pos|size)[XYZ]?|MATH\.(tau|e|pi)))", Name.Variable),
            (r"\$[a-zA-Z0-9_]+", Name.Variable),
            (r"(?i)[+\-*/^=<>!]+|\b(equ|gtr|les|geq|leq)\b", Operator),
            (r"[A-Za-z_][A-Za-z0-9_]*", Name),
            (r".", Text),
        ]
    }


def setup(app):
    app.add_lexer("bigs", BigsLexer)
    return {"version": "1.0", "parallel_read_safe": True}