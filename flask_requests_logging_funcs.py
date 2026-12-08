"""مولّد تلقائياً — مكتبة flask_requests_logging لـ APL.

مكتبة flask_requests_logging للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_requests_logging، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_REQUESTS_LOGGING_FUNCS = {
    "فلاسك_ريكويستس_تسجيل_دونت_سجل_مي": "flask_requests_logging.dont_log_me",
    "فلاسك_ريكويستس_تسجيل_فلاسك_ريكويستس_تسجيل": "flask_requests_logging.FlaskRequestsLogging",
}

FLASK_REQUESTS_LOGGING_CONSTS = {
}

IMPORT_MODULES = ['flask_requests_logging']
IMPORT_CHECK = r"(?<![\w.])(?:flask_requests_logging)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_REQUESTS_LOGGING_HELP = [
    "# flask_requests_logging - مكتبة flask_requests_logging للغة APL",
]

_FLASK_REQUESTS_LOGGING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_requests_logging_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_REQUESTS_LOGGING_CONSTS:
        return FLASK_REQUESTS_LOGGING_CONSTS[word]
    if word in FLASK_REQUESTS_LOGGING_FUNCS:
        return FLASK_REQUESTS_LOGGING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_REQUESTS_LOGGING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_REQUESTS_LOGGING_TOKEN.sub(_flask_requests_logging_replace, text)
