"""مولّد تلقائياً — مكتبة pylibyear لـ APL.

مكتبة libyear للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية libyear، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYLIBYEAR_FUNCS = {
    "ليبير_بيبي_جلب_بيبي_بيانات": "libyear.pypi.get_pypi_data",
    "ليبير_بيبي_جلب_فيرسيون": "libyear.pypi.get_version",
    "ليبير_بيبي_جلب_فيرسيون_ريليس_داتيس": "libyear.pypi.get_version_release_dates",
    "ليبير_بيبي_جلب_ليب_أيام": "libyear.pypi.get_lib_days",
    "ليبير_بيبي_جلب_نو_من_ريليسيس": "libyear.pypi.get_no_of_releases",
    "ليبير_بيبي_كلين_فيرسيون": "libyear.pypi.clean_version",
    "ليبير_تومل_حمّل_ريكويريمينتس_فروم_تومل": "libyear.toml.load_requirements_from_toml",
    "ليبير_ريسولتس_ريسولتس": "libyear.results.Results",
    "ليبير_ريسولتس_ريسولتس_إلى_جسون": "libyear.results.results_to_json",
    "ليبير_ريسولتس_ريسولتس_إلى_ستداوت": "libyear.results.results_to_stdout",
    "ليبير_ريسولتس_كالكولات_ريسولتس": "libyear.results.calculate_results",
    "ليبير_مين_تومل": "libyear.main.toml",
    "ليبير_مين_ريندير_ريسولتس": "libyear.main.render_results",
    "ليبير_مين_فيرسيون_رد_نداء": "libyear.main.version_callback",
    "ليبير_مين_مين": "libyear.main.main",
    "ليبير_مين_نص": "libyear.main.text",
    "ليبير_وتيلس_جلب_ريكويريمينت_اسم_اند_فيرسيون": "libyear.utils.get_requirement_name_and_version",
    "ليبير_وتيلس_حمّل_ريكويريمينتس": "libyear.utils.load_requirements",
    "ليبير_وتيلس_فاليدات_ملف_مسار": "libyear.utils.validate_file_path",
    "ليبير_وتيلس_هل_ريكويريمينت": "libyear.utils.is_requirement",
}

PYLIBYEAR_CONSTS = {
    "ليبير_وتيلس_ريكويريمينت_NAME_RE": "libyear.utils.REQUIREMENT_NAME_RE",
    "ليبير_وتيلس_ريكويريمينت_فيرسيون_LTE_RE": "libyear.utils.REQUIREMENT_VERSION_LTE_RE",
    "ليبير_وتيلس_ريكويريمينت_فيرسيون_LT_RE": "libyear.utils.REQUIREMENT_VERSION_LT_RE",
}

IMPORT_MODULES = ['libyear', 'libyear.main', 'libyear.pypi', 'libyear.results', 'libyear.toml', 'libyear.utils']
IMPORT_CHECK = r"(?<![\w.])(?:libyear)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYLIBYEAR_HELP = [
    "# pylibyear - مكتبة libyear للغة APL",
]

_PYLIBYEAR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pylibyear_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYLIBYEAR_CONSTS:
        return PYLIBYEAR_CONSTS[word]
    if word in PYLIBYEAR_FUNCS:
        return PYLIBYEAR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYLIBYEAR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYLIBYEAR_TOKEN.sub(_pylibyear_replace, text)
