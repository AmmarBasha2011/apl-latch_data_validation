"""مولّد تلقائياً — مكتبة latch_data_validation لـ APL.

مكتبة latch_data_validation للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية latch_data_validation، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LATCH_DATA_VALIDATION_FUNCS = {
    "لاتش_فاليديشن_بيانات_فاليداتيون_بريتيفي": "latch_data_validation.data_validation.prettify",
    "لاتش_فاليديشن_بيانات_فاليداتيون_بيانات_فاليداتيون_خطأ": "latch_data_validation.data_validation.DataValidationError",
    "لاتش_فاليديشن_بيانات_فاليداتيون_بيانات_فاليداتيون_خطأ_جسون": "latch_data_validation.data_validation.DataValidationError.json",
    "لاتش_فاليديشن_بيانات_فاليداتيون_بيانات_فاليداتيون_خطأ_يكسبلين": "latch_data_validation.data_validation.DataValidationError.explain",
    "لاتش_فاليديشن_بيانات_فاليداتيون_ريندير_نيستي_أسطر": "latch_data_validation.data_validation.render_nesty_lines",
    "لاتش_فاليديشن_بيانات_فاليداتيون_فاليدات": "latch_data_validation.data_validation.validate",
    "لاتش_فاليديشن_بيانات_فاليداتيون_ونتراسيد_فاليدات": "latch_data_validation.data_validation.untraced_validate",
    "لاتش_فاليديشن_بيانات_فاليداتيون_ينيت": "latch_data_validation.data_validation.init",
}

LATCH_DATA_VALIDATION_CONSTS = {
}

IMPORT_MODULES = ['latch_data_validation', 'latch_data_validation.data_validation']
IMPORT_CHECK = r"(?<![\w.])(?:latch_data_validation)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LATCH_DATA_VALIDATION_HELP = [
    "# latch_data_validation - مكتبة latch_data_validation للغة APL",
]

_LATCH_DATA_VALIDATION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _latch_data_validation_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LATCH_DATA_VALIDATION_CONSTS:
        return LATCH_DATA_VALIDATION_CONSTS[word]
    if word in LATCH_DATA_VALIDATION_FUNCS:
        return LATCH_DATA_VALIDATION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LATCH_DATA_VALIDATION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LATCH_DATA_VALIDATION_TOKEN.sub(_latch_data_validation_replace, text)
