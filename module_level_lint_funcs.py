"""مولّد تلقائياً — مكتبة module_level_lint لـ APL.

مكتبة module_level_lint للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية module_level_lint، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MODULE_LEVEL_LINT_FUNCS = {
    "مودول_ليفيل_لينت_بلوجين": "module_level_lint.Plugin",
    "مودول_ليفيل_لينت_بلوجين_أضف_خيارات": "module_level_lint.Plugin.add_options",
    "مودول_ليفيل_لينت_بلوجين_بارس_خيارات": "module_level_lint.Plugin.parse_options",
    "مودول_ليفيل_لينت_بلوجين_شغّل": "module_level_lint.Plugin.run",
    "مودول_ليفيل_لينت_خطأ_خطأ": "module_level_lint.error.Error",
    "مودول_ليفيل_لينت_فورمات_تريم_أسطر": "module_level_lint.format.trim_lines",
    "مودول_ليفيل_لينت_فورمات_كسول_فورمات": "module_level_lint.format.lazy_format",
    "مودول_ليفيل_لينت_فورمات_كسول_فيسيتور": "module_level_lint.format.LazyVisitor",
    "مودول_ليفيل_لينت_فورمات_كسول_فيسيتور_فيسيت_مودول": "module_level_lint.format.LazyVisitor.visit_Module",
    "مودول_ليفيل_لينت_لينت_فيسيتور": "module_level_lint.lint.Visitor",
    "مودول_ليفيل_لينت_لينت_فيسيتور_تشيك": "module_level_lint.lint.Visitor.check",
    "مودول_ليفيل_لينت_لينت_فيسيتور_فيسيت_مودول": "module_level_lint.lint.Visitor.visit_Module",
    "مودول_ليفيل_لينت_لينت_نود_نوع": "module_level_lint.lint.NodeType",
    "مودول_ليفيل_لينت_وتيلس_هل_دوندير": "module_level_lint.utils.is_dunder",
    "مودول_ليفيل_لينت_وتيلس_هل_فوتور_يمبورت": "module_level_lint.utils.is_future_import",
    "مودول_ليفيل_لينت_وتيلس_هل_مودول_دوكسترينج": "module_level_lint.utils.is_module_docstring",
}

MODULE_LEVEL_LINT_CONSTS = {
    "مودول_ليفيل_لينت_خطأ_خطأ_مل01": "module_level_lint.error.Error.MLL001",
    "مودول_ليفيل_لينت_خطأ_خطأ_مل02": "module_level_lint.error.Error.MLL002",
    "مودول_ليفيل_لينت_خطأ_خطأ_مل03": "module_level_lint.error.Error.MLL003",
    "مودول_ليفيل_لينت_خطأ_خطأ_مل04": "module_level_lint.error.Error.MLL004",
    "مودول_ليفيل_لينت_لينت_نود_نوع_OTHER_CODE": "module_level_lint.lint.NodeType.OTHER_CODE",
    "مودول_ليفيل_لينت_لينت_نود_نوع_فوتور_يمبورت": "module_level_lint.lint.NodeType.FUTURE_IMPORT",
    "مودول_ليفيل_لينت_لينت_نود_نوع_مودول_دوكسترينج": "module_level_lint.lint.NodeType.MODULE_DOCSTRING",
    "مودول_ليفيل_لينت_لينت_نود_نوع_مودول_دوندير": "module_level_lint.lint.NodeType.MODULE_DUNDER",
    "مودول_ليفيل_لينت_لينت_نود_نوع_ونينيتياليزيد": "module_level_lint.lint.NodeType.UNINITIALIZED",
    "مودول_ليفيل_لينت_وتيلس_دوندير_باتيرن": "module_level_lint.utils.DUNDER_PATTERN",
}

IMPORT_MODULES = ['module_level_lint', 'module_level_lint.error', 'module_level_lint.format', 'module_level_lint.lint', 'module_level_lint.utils']
IMPORT_CHECK = r"(?<![\w.])(?:module_level_lint)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MODULE_LEVEL_LINT_HELP = [
    "# module_level_lint - مكتبة module_level_lint للغة APL",
]

_MODULE_LEVEL_LINT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _module_level_lint_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MODULE_LEVEL_LINT_CONSTS:
        return MODULE_LEVEL_LINT_CONSTS[word]
    if word in MODULE_LEVEL_LINT_FUNCS:
        return MODULE_LEVEL_LINT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MODULE_LEVEL_LINT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MODULE_LEVEL_LINT_TOKEN.sub(_module_level_lint_replace, text)
