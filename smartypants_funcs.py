"""مولّد تلقائياً — مكتبة smartypants لـ APL.

مكتبة smartypants للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية smartypants، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SMARTYPANTS_FUNCS = {
    "سمارتيبانتس_بروسيس_يسكابيس": "smartypants.process_escapes",
    "سمارتيبانتس_سمارتيبانتس": "smartypants.smartypants",
    "سمارتيبانتس_كونفيرت_باكتيكس": "smartypants.convert_backticks",
    "سمارتيبانتس_كونفيرت_داشيس": "smartypants.convert_dashes",
    "سمارتيبانتس_كونفيرت_داشيس_ولدستشول": "smartypants.convert_dashes_oldschool",
    "سمارتيبانتس_كونفيرت_داشيس_ولدستشول_ينفيرتيد": "smartypants.convert_dashes_oldschool_inverted",
    "سمارتيبانتس_كونفيرت_سينجل_باكتيكس": "smartypants.convert_single_backticks",
    "سمارتيبانتس_كونفيرت_كوتيس": "smartypants.convert_quotes",
    "سمارتيبانتس_كونفيرت_يليبسيس": "smartypants.convert_ellipses",
    "سمارتيبانتس_كونفيرت_ينتيتيس": "smartypants.convert_entities",
}

SMARTYPANTS_CONSTS = {
}

IMPORT_MODULES = ['smartypants']
IMPORT_CHECK = r"(?<![\w.])(?:smartypants)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SMARTYPANTS_HELP = [
    "# smartypants - مكتبة smartypants للغة APL",
]

_SMARTYPANTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _smartypants_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SMARTYPANTS_CONSTS:
        return SMARTYPANTS_CONSTS[word]
    if word in SMARTYPANTS_FUNCS:
        return SMARTYPANTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SMARTYPANTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SMARTYPANTS_TOKEN.sub(_smartypants_replace, text)
