"""مولّد تلقائياً — مكتبة aiocron لـ APL.

مكتبة aiocron للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiocron، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOCRON_FUNCS = {
    "يوكرون_كرون": "aiocron.Cron",
    "يوكرون_كرون_إيقاف": "aiocron.Cron.stop",
    "يوكرون_كرون_استدعاء_التالي": "aiocron.Cron.call_next",
    "يوكرون_كرون_استدعاء_فونك": "aiocron.Cron.call_func",
    "يوكرون_كرون_التالي": "aiocron.Cron.next",
    "يوكرون_كرون_بدء": "aiocron.Cron.start",
    "يوكرون_كرون_جلب_التالي": "aiocron.Cron.get_next",
    "يوكرون_كرون_ضبط_نتيجة": "aiocron.Cron.set_result",
    "يوكرون_كرون_ينيتياليز": "aiocron.Cron.initialize",
    "يوكرون_كرونتاب": "aiocron.crontab",
    "يوكرون_نول_رد_نداء": "aiocron.null_callback",
    "يوكرون_وراب_فونك": "aiocron.wrap_func",
}

AIOCRON_CONSTS = {
}

IMPORT_MODULES = ['aiocron']
IMPORT_CHECK = r"(?<![\w.])(?:aiocron)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOCRON_HELP = [
    "# aiocron - مكتبة aiocron للغة APL",
]

_AIOCRON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiocron_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOCRON_CONSTS:
        return AIOCRON_CONSTS[word]
    if word in AIOCRON_FUNCS:
        return AIOCRON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOCRON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOCRON_TOKEN.sub(_aiocron_replace, text)
