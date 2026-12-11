"""مولّد تلقائياً — مكتبة hashin لـ APL.

مكتبة hashin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hashin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HASHIN_FUNCS = {
    "هاشين_اميند_ريكويريمينتس_كونتينت": "hashin.amend_requirements_content",
    "هاشين_باكاج_خطأ": "hashin.PackageError",
    "هاشين_باكاج_نوت_فاوند_خطأ": "hashin.PackageNotFoundError",
    "هاشين_بر_دونلود_باكاجيس": "hashin.pre_download_packages",
    "هاشين_جلب_بارسير": "hashin.get_parser",
    "هاشين_جلب_باكاج_بيانات": "hashin.get_package_data",
    "هاشين_جلب_باكاج_هاشيس": "hashin.get_package_hashes",
    "هاشين_جلب_ريليسيس_هاشيس": "hashin.get_releases_hashes",
    "هاشين_جلب_لاتيست_فيرسيون": "hashin.get_latest_version",
    "هاشين_ريليس_ورل_ميتاداتا": "hashin.release_url_metadata",
    "هاشين_شغّل": "hashin.run",
    "هاشين_شغّل_باكاجيس": "hashin.run_packages",
    "هاشين_صفّي_ريليسيس": "hashin.filter_releases",
    "هاشين_مين": "hashin.main",
    "هاشين_نو_فيرسيونس_خطأ": "hashin.NoVersionsError",
    "هاشين_يكسباند_بيثون_فيرسيون": "hashin.expand_python_version",
    "هاشين_ينتيراكتيف_وبجراد_ريكويست": "hashin.interactive_upgrade_request",
}

HASHIN_CONSTS = {
    "هاشين_افتراضي_INDEX_URL": "hashin.DEFAULT_INDEX_URL",
    "هاشين_افتراضي_الجوريثم": "hashin.DEFAULT_ALGORITHM",
}

IMPORT_MODULES = ['hashin']
IMPORT_CHECK = r"(?<![\w.])(?:hashin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HASHIN_HELP = [
    "# hashin - مكتبة hashin للغة APL",
]

_HASHIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hashin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HASHIN_CONSTS:
        return HASHIN_CONSTS[word]
    if word in HASHIN_FUNCS:
        return HASHIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HASHIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HASHIN_TOKEN.sub(_hashin_replace, text)
