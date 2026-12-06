"""مولّد تلقائياً — مكتبة memory_tempfile لـ APL.

مكتبة memory_tempfile للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية memory_tempfile، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MEMORY_TEMPFILE_FUNCS = {
    "ميموري_تيمبفيل_ميموري_تيمبفيل_ميموري_تيمبفيل": "memory_tempfile.memory_tempfile.MemoryTempfile",
    "ميموري_تيمبفيل_ميموري_تيمبفيل_ميموري_تيمبفيل_تيمبوراري_ديريكتوري": "memory_tempfile.memory_tempfile.MemoryTempfile.TemporaryDirectory",
    "ميموري_تيمبفيل_ميموري_تيمبفيل_ميموري_تيمبفيل_تيمبوراري_ملف": "memory_tempfile.memory_tempfile.MemoryTempfile.TemporaryFile",
    "ميموري_تيمبفيل_ميموري_تيمبفيل_ميموري_تيمبفيل_جلب_وسابل_ميم_تيمبدير_باثس": "memory_tempfile.memory_tempfile.MemoryTempfile.get_usable_mem_tempdir_paths",
    "ميموري_تيمبفيل_ميموري_تيمبفيل_ميموري_تيمبفيل_جيتيمبدير": "memory_tempfile.memory_tempfile.MemoryTempfile.gettempdir",
    "ميموري_تيمبفيل_ميموري_تيمبفيل_ميموري_تيمبفيل_جيتيمبديرب": "memory_tempfile.memory_tempfile.MemoryTempfile.gettempdirb",
    "ميموري_تيمبفيل_ميموري_تيمبفيل_ميموري_تيمبفيل_جيتيمبريفيكس": "memory_tempfile.memory_tempfile.MemoryTempfile.gettempprefix",
    "ميموري_تيمبفيل_ميموري_تيمبفيل_ميموري_تيمبفيل_جيتيمبريفيكسب": "memory_tempfile.memory_tempfile.MemoryTempfile.gettempprefixb",
    "ميموري_تيمبفيل_ميموري_تيمبفيل_ميموري_تيمبفيل_سبوليد_تيمبوراري_ملف": "memory_tempfile.memory_tempfile.MemoryTempfile.SpooledTemporaryFile",
    "ميموري_تيمبفيل_ميموري_تيمبفيل_ميموري_تيمبفيل_فاوند_ميم_تيمبدير": "memory_tempfile.memory_tempfile.MemoryTempfile.found_mem_tempdir",
    "ميموري_تيمبفيل_ميموري_تيمبفيل_ميموري_تيمبفيل_مكدتيمب": "memory_tempfile.memory_tempfile.MemoryTempfile.mkdtemp",
    "ميموري_تيمبفيل_ميموري_تيمبفيل_ميموري_تيمبفيل_مكستيمب": "memory_tempfile.memory_tempfile.MemoryTempfile.mkstemp",
    "ميموري_تيمبفيل_ميموري_تيمبفيل_ميموري_تيمبفيل_ناميد_تيمبوراري_ملف": "memory_tempfile.memory_tempfile.MemoryTempfile.NamedTemporaryFile",
    "ميموري_تيمبفيل_ميموري_تيمبفيل_ميموري_تيمبفيل_وسينج_ميم_تيمبدير": "memory_tempfile.memory_tempfile.MemoryTempfile.using_mem_tempdir",
}

MEMORY_TEMPFILE_CONSTS = {
}

IMPORT_MODULES = ['memory_tempfile', 'memory_tempfile.memory_tempfile']
IMPORT_CHECK = r"(?<![\w.])(?:memory_tempfile)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MEMORY_TEMPFILE_HELP = [
    "# memory_tempfile - مكتبة memory_tempfile للغة APL",
]

_MEMORY_TEMPFILE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _memory_tempfile_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MEMORY_TEMPFILE_CONSTS:
        return MEMORY_TEMPFILE_CONSTS[word]
    if word in MEMORY_TEMPFILE_FUNCS:
        return MEMORY_TEMPFILE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MEMORY_TEMPFILE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MEMORY_TEMPFILE_TOKEN.sub(_memory_tempfile_replace, text)
