"""مولّد تلقائياً — مكتبة joltax لـ APL.

مكتبة joltax للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية joltax، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JOLTAX_FUNCS = {
    "جولتاكس_جولتري_جول_تري": "joltax.joltree.JolTree",
    "جولتاكس_جولتري_جول_تري_انوتات": "joltax.joltree.JolTree.annotate",
    "جولتاكس_جولتري_جول_تري_بويلد_فروم_دمب": "joltax.joltree.JolTree.build_from_dmp",
    "جولتاكس_جولتري_جول_تري_جلب_اسم": "joltax.joltree.JolTree.get_name",
    "جولتاكس_جولتري_جول_تري_جلب_ديستانك": "joltax.joltree.JolTree.get_distance",
    "جولتاكس_جولتري_جول_تري_جلب_ديستانك_باتش": "joltax.joltree.JolTree.get_distance_batch",
    "جولتاكس_جولتري_جول_تري_جلب_رانك": "joltax.joltree.JolTree.get_rank",
    "جولتاكس_جولتري_جول_تري_جلب_كلاد": "joltax.joltree.JolTree.get_clade",
    "جولتاكس_جولتري_جول_تري_جلب_كلاد_عند_رانك": "joltax.joltree.JolTree.get_clade_at_rank",
    "جولتاكس_جولتري_جول_تري_جلب_كومون_اسم": "joltax.joltree.JolTree.get_common_name",
    "جولتاكس_جولتري_جول_تري_جلب_لكا": "joltax.joltree.JolTree.get_lca",
    "جولتاكس_جولتري_جول_تري_جلب_لكا_باتش": "joltax.joltree.JolTree.get_lca_batch",
    "جولتاكس_جولتري_جول_تري_جلب_لينيج": "joltax.joltree.JolTree.get_lineage",
    "جولتاكس_جولتري_جول_تري_حمّل": "joltax.joltree.JolTree.load",
    "جولتاكس_جولتري_جول_تري_ساف": "joltax.joltree.JolTree.save",
    "جولتاكس_جولتري_جول_تري_سيرتش_اسم": "joltax.joltree.JolTree.search_name",
    "جولتاكس_يكسيبتيونس_تاكس_ID_نوت_فاوند_خطأ": "joltax.exceptions.TaxIDNotFoundError",
    "جولتاكس_يكسيبتيونس_تاكسونومي_ينتيجريتي_خطأ": "joltax.exceptions.TaxonomyIntegrityError",
}

JOLTAX_CONSTS = {
    "جولتاكس_جولتري_مينيموم_CACHE_فيرسيون": "joltax.joltree.MINIMUM_CACHE_VERSION",
}

IMPORT_MODULES = ['joltax', 'joltax.exceptions', 'joltax.joltree']
IMPORT_CHECK = r"(?<![\w.])(?:joltax)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JOLTAX_HELP = [
    "# joltax - مكتبة joltax للغة APL",
]

_JOLTAX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _joltax_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JOLTAX_CONSTS:
        return JOLTAX_CONSTS[word]
    if word in JOLTAX_FUNCS:
        return JOLTAX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JOLTAX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JOLTAX_TOKEN.sub(_joltax_replace, text)
