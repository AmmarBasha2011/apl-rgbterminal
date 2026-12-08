"""مولّد تلقائياً — مكتبة rgbterminal لـ APL.

مكتبة rgbterminal للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rgbterminal، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RGBTERMINAL_FUNCS = {
    "رجبتيرمينال_كور_RGB_نص": "rgbterminal.core.RGBText",
    "رجبتيرمينال_كور_RGB_نص_فاكتوري": "rgbterminal.core.RGBTextFactory",
    "رجبتيرمينال_كور_RGB_نص_فاكتوري_ت": "rgbterminal.core.RGBTextFactory.t",
    "رجبتيرمينال_كور_RGB_نص_فاكتوري_ت_ترويكولور": "rgbterminal.core.RGBTextFactory.t_truecolor",
    "رجبتيرمينال_كور_RGB_نص_فاكتوري_نص": "rgbterminal.core.RGBTextFactory.text",
    "رجبتيرمينال_كور_انيماتيد_جرادينت_برينت": "rgbterminal.core.animated_gradient_print",
    "رجبتيرمينال_كور_جرادينت_نص": "rgbterminal.core.GradientText",
    "رجبتيرمينال_كور_جرادينت_نص_فاكتوري": "rgbterminal.core.GradientTextFactory",
    "رجبتيرمينال_كور_جرادينت_نص_فاكتوري_ت": "rgbterminal.core.GradientTextFactory.t",
    "رجبتيرمينال_كور_جرادينت_نص_فاكتوري_نص": "rgbterminal.core.GradientTextFactory.text",
}

RGBTERMINAL_CONSTS = {
}

IMPORT_MODULES = ['rgbterminal', 'rgbterminal.core']
IMPORT_CHECK = r"(?<![\w.])(?:rgbterminal)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RGBTERMINAL_HELP = [
    "# rgbterminal - مكتبة rgbterminal للغة APL",
]

_RGBTERMINAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rgbterminal_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RGBTERMINAL_CONSTS:
        return RGBTERMINAL_CONSTS[word]
    if word in RGBTERMINAL_FUNCS:
        return RGBTERMINAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RGBTERMINAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RGBTERMINAL_TOKEN.sub(_rgbterminal_replace, text)
