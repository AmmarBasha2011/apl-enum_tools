"""مولّد تلقائياً — مكتبة enum_tools لـ APL.

مكتبة enum_tools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية enum_tools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ENUM_TOOLS_FUNCS = {
    "ينوم_تولس_دوكومينتاتيون_بارس_توكينس": "enum_tools.documentation.parse_tokens",
    "ينوم_تولس_دوكومينتاتيون_جلب_أساس_يندينت": "enum_tools.documentation.get_base_indent",
    "ينوم_تولس_دوكومينتاتيون_جلب_توكينس": "enum_tools.documentation.get_tokens",
    "ينوم_تولس_دوكومينتاتيون_جلب_ديدينتيد_سطر": "enum_tools.documentation.get_dedented_line",
    "ينوم_تولس_دوكومينتاتيون_دوكومينت_ميمبير": "enum_tools.documentation.document_member",
    "ينوم_تولس_دوكومينتاتيون_دوكومينت_ينوم": "enum_tools.documentation.document_enum",
    "ينوم_تولس_دوكومينتاتيون_دوكومينتيد_ينوم": "enum_tools.documentation.DocumentedEnum",
    "ينوم_تولس_دوكومينتاتيون_مولتيبل_دوكسترينجس_وارنينج": "enum_tools.documentation.MultipleDocstringsWarning",
    "ينوم_تولس_ديمو_بيوبل": "enum_tools.demo.People",
    "ينوم_تولس_ديمو_بيوبل_اس_قائمة": "enum_tools.demo.People.as_list",
    "ينوم_تولس_ديمو_بيوبل_تكرار_قيم": "enum_tools.demo.People.iter_values",
    "ينوم_تولس_ديمو_ستاتوس_أعلام": "enum_tools.demo.StatusFlags",
    "ينوم_تولس_ديمو_ستاتوس_أعلام_يملك_يروريد": "enum_tools.demo.StatusFlags.has_errored",
    "ينوم_تولس_ديمو_نو_ميثودس": "enum_tools.demo.NoMethods",
    "ينوم_تولس_ديمو_نو_ميمبير_دوك": "enum_tools.demo.NoMemberDoc",
    "ينوم_تولس_كوستوم_ينومس_اوتو_رقم_ينوم": "enum_tools.custom_enums.AutoNumberEnum",
    "ينوم_تولس_كوستوم_ينومس_دوبليكات_فري_ينوم": "enum_tools.custom_enums.DuplicateFreeEnum",
    "ينوم_تولس_كوستوم_ينومس_صحيح_ينوم": "enum_tools.custom_enums.IntEnum",
    "ينوم_تولس_كوستوم_ينومس_ميمبير_دير_ينوم": "enum_tools.custom_enums.MemberDirEnum",
    "ينوم_تولس_كوستوم_ينومس_نص_ينوم": "enum_tools.custom_enums.StrEnum",
    "ينوم_تولس_كوستوم_ينومس_ورديريد_ينوم": "enum_tools.custom_enums.OrderedEnum",
    "ينوم_تولس_كوستوم_ينومس_يتيرابل_صحيح_علم": "enum_tools.custom_enums.IterableIntFlag",
    "ينوم_تولس_كوستوم_ينومس_يتيرابل_علم": "enum_tools.custom_enums.IterableFlag",
    "ينوم_تولس_وتيلس_جلب_أساس_وبجيكت": "enum_tools.utils.get_base_object",
    "ينوم_تولس_وتيلس_هل_علم": "enum_tools.utils.is_flag",
    "ينوم_تولس_وتيلس_هل_ينوم": "enum_tools.utils.is_enum",
    "ينوم_تولس_وتيلس_هل_ينوم_ميمبير": "enum_tools.utils.is_enum_member",
    "ينوم_تولس_وتيلس_يملك_MRO": "enum_tools.utils.HasMRO",
}

ENUM_TOOLS_CONSTS = {
    "ينوم_تولس_دوكومينتاتيون_ينتيراكتيف": "enum_tools.documentation.INTERACTIVE",
}

IMPORT_MODULES = ['enum_tools', 'enum_tools.custom_enums', 'enum_tools.demo', 'enum_tools.documentation', 'enum_tools.utils']
IMPORT_CHECK = r"(?<![\w.])(?:enum_tools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ENUM_TOOLS_HELP = [
    "# enum_tools - مكتبة enum_tools للغة APL",
]

_ENUM_TOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _enum_tools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ENUM_TOOLS_CONSTS:
        return ENUM_TOOLS_CONSTS[word]
    if word in ENUM_TOOLS_FUNCS:
        return ENUM_TOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ENUM_TOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ENUM_TOOLS_TOKEN.sub(_enum_tools_replace, text)
