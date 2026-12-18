"""مولّد تلقائياً — مكتبة async_retrying_ng لـ APL.

مكتبة async_retrying_ng للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية async_retrying_ng، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASYNC_RETRYING_NG_FUNCS = {
    "أسينك_ريتري_إن_جي_إعادة_محاولة": "async_retrying_ng.retry",
    "أسينك_ريتري_إن_جي_إعادة_محاولة_خطأ": "async_retrying_ng.RetryError",
    "أسينك_ريتري_إن_جي_رد_نداء": "async_retrying_ng.callback",
    "أسينك_ريتري_إن_جي_شرط_خطأ": "async_retrying_ng.ConditionError",
    "أسينك_ريتري_إن_جي_ونبارتيال": "async_retrying_ng.unpartial",
    "أسينك_ريتري_إن_جي_يسيكسيبتيون": "async_retrying_ng.isexception",
}

ASYNC_RETRYING_NG_CONSTS = {
}

IMPORT_MODULES = ['async_retrying_ng']
IMPORT_CHECK = r"(?<![\w.])(?:async_retrying_ng)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASYNC_RETRYING_NG_HELP = [
    "# async_retrying_ng - مكتبة async_retrying_ng للغة APL",
]

_ASYNC_RETRYING_NG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _async_retrying_ng_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASYNC_RETRYING_NG_CONSTS:
        return ASYNC_RETRYING_NG_CONSTS[word]
    if word in ASYNC_RETRYING_NG_FUNCS:
        return ASYNC_RETRYING_NG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASYNC_RETRYING_NG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASYNC_RETRYING_NG_TOKEN.sub(_async_retrying_ng_replace, text)
