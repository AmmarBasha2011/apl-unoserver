"""مولّد تلقائياً — مكتبة unoserver لـ APL.

مكتبة unoserver للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية unoserver، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UNOSERVER_FUNCS = {
    "ونوسيرفير_كلينت_بينج_مين": "unoserver.client.ping_main",
    "ونوسيرفير_كلينت_كومبارير_مين": "unoserver.client.comparer_main",
    "ونوسيرفير_كلينت_كونفيرتير_مين": "unoserver.client.converter_main",
    "ونوسيرفير_كلينت_ونو_كلينت": "unoserver.client.UnoClient",
    "ونوسيرفير_كلينت_ونو_كلينت_سيرفير_معلومات": "unoserver.client.UnoClient.server_info",
    "ونوسيرفير_كلينت_ونو_كلينت_كومبار": "unoserver.client.UnoClient.compare",
    "ونوسيرفير_كلينت_ونو_كلينت_كونفيرت": "unoserver.client.UnoClient.convert",
}

UNOSERVER_CONSTS = {
    "ونوسيرفير_كلينت_API_فيرسيون": "unoserver.client.API_VERSION",
    "ونوسيرفير_كلينت_SFX_صفّي_يكسبورت": "unoserver.client.SFX_FILTER_EXPORT",
    "ونوسيرفير_كلينت_SFX_صفّي_يمبورت": "unoserver.client.SFX_FILTER_IMPORT",
}

IMPORT_MODULES = ['unoserver', 'unoserver.client']
IMPORT_CHECK = r"(?<![\w.])(?:unoserver)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UNOSERVER_HELP = [
    "# unoserver - مكتبة unoserver للغة APL",
]

_UNOSERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _unoserver_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UNOSERVER_CONSTS:
        return UNOSERVER_CONSTS[word]
    if word in UNOSERVER_FUNCS:
        return UNOSERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UNOSERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UNOSERVER_TOKEN.sub(_unoserver_replace, text)
