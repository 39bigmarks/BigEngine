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
            (r"\b(^\s*if|inline)\b", Keyword),
            (r"^\s*--.*", Keyword.Namespace),
            (r"\b((key|mouse)(up|down|release|press)|log(?:err)?|quit|(move|rot|size)[XYZ]?)\b", Name.Function),
            (r"\b\d+(\.\d+)?\b", Number),
            (r"(?i)(key(?:up|down|release|press))(\s+)([a-z]|leftshift|rightshift|leftcontrol|rightcontrol|escape|space|backspace|enter|leftalt|rightalt|leftsuper|rightsuper|zero|one|two|three|four|five|six|seven|eight|nine|semicolon|equal|apostrophe|comma|minus|slash|tab|insert|delete|right|left|up|down|pageup|pagedown|home|end|capslock|scrolllock|numlock|printscreen|pause|f1|f2|f3|f4|f5|f6|f7|f8|f9|f10|f11|f12|keyboardmenu|leftbracket|rightbracket|backslash|grave|kp0|kp1|kp2|kp3|kp4|kp5|kp6|kp7|kp8|kp9|kpdecimal|kpdivide|kpmultiply|kpsubtract|kpadd|kpenter|kpequal|back|menu|volumeup|volumedown)", bygroups(Name.Function, Text, Name.Function)),
            (r"@(?:fps|br|wWidth|wHeight|wX|wY|sWidth|sHeight|mouse(Pos|Delta)[XY]?|dt|(pos|size)[XYZ]?|MATH\.(tau|e|pi))", Name.Variable),
            (r"\$[a-zA-Z0-9_]+", Name.Variable),
            (r"[+\-*/^=<>!]+", Operator),
            (r"[A-Za-z_][A-Za-z0-9_]*", Name),
            (r".", Text),
        ]
    }


def setup(app):
    app.add_lexer("bigs", BigsLexer)
    return {"version": "1.0", "parallel_read_safe": True}