"""مولّد تلقائياً — مكتبة bump لـ APL.

مكتبة bump للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bump، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BUMP_FUNCS = {
    "بومب_إعداد": "bump.Config",
    "بومب_إعداد_جلب": "bump.Config.get",
    "بومب_جد_فيرسيون": "bump.find_version",
    "بومب_جد_فيرسيون_ين_تومل": "bump.find_version_in_toml",
    "بومب_حدّث_فيرسيون_ين_تومل": "bump.update_version_in_toml",
    "بومب_سيم_فير": "bump.SemVer",
    "بومب_سيم_فير_بارس": "bump.SemVer.parse",
    "بومب_سيم_فير_بومب": "bump.SemVer.bump",
    "بومب_نو_فيرسيون_فاوند": "bump.NoVersionFound",
}

BUMP_CONSTS = {
}

IMPORT_MODULES = ['bump']
IMPORT_CHECK = r"(?<![\w.])(?:bump)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BUMP_HELP = [
    "# bump - مكتبة bump للغة APL",
]

_BUMP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bump_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BUMP_CONSTS:
        return BUMP_CONSTS[word]
    if word in BUMP_FUNCS:
        return BUMP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BUMP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BUMP_TOKEN.sub(_bump_replace, text)
