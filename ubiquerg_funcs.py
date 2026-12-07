"""مولّد تلقائياً — مكتبة ubiquerg لـ APL.

مكتبة ubiquerg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ubiquerg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UBIQUERG_FUNCS = {
    "وبيكويرج_باثس_بارس_ريجيستري_مسار": "ubiquerg.paths.parse_registry_path",
    "وبيكويرج_باثس_بارس_ريجيستري_مسار_صارم": "ubiquerg.paths.parse_registry_path_strict",
    "وبيكويرج_باثس_مكابس": "ubiquerg.paths.mkabs",
    "وبيكويرج_باثس_يكسباندباث": "ubiquerg.paths.expandpath",
    "وبيكويرج_سيستيم_هل_كوماند_كالابل": "ubiquerg.system.is_command_callable",
    "وبيكويرج_سيستيم_هل_وريتابل": "ubiquerg.system.is_writable",
    "وبيكويرج_فيليس_إنشاء_قفل": "ubiquerg.files.create_lock",
    "وبيكويرج_فيليس_إنشاء_ملف_راسيفري": "ubiquerg.files.create_file_racefree",
    "وبيكويرج_فيليس_احذف_قفل": "ubiquerg.files.remove_lock",
    "وبيكويرج_فيليس_انتظار_فور_قفل": "ubiquerg.files.wait_for_lock",
    "وبيكويرج_فيليس_تشيكسوم": "ubiquerg.files.checksum",
    "وبيكويرج_فيليس_حجم": "ubiquerg.files.size",
    "وبيكويرج_فيليس_حجم_ملف_إلى_نص": "ubiquerg.files.filesize_to_str",
    "وبيكويرج_فيليس_ماك_قفل_مسار": "ubiquerg.files.make_lock_path",
    "وبيكويرج_فيليس_ونتار": "ubiquerg.files.untar",
    "وبيكويرج_كلي_تولس_فيرسيون_ين_هيلب_بارسير": "ubiquerg.cli_tools.VersionInHelpParser",
    "وبيكويرج_كلي_تولس_فيرسيون_ين_هيلب_بارسير_ارج_ديفاولتس": "ubiquerg.cli_tools.VersionInHelpParser.arg_defaults",
    "وبيكويرج_كلي_تولس_فيرسيون_ين_هيلب_بارسير_توب_ليفيل_ارجس": "ubiquerg.cli_tools.VersionInHelpParser.top_level_args",
    "وبيكويرج_كلي_تولس_فيرسيون_ين_هيلب_بارسير_ديستس_حسب_سوبارسير": "ubiquerg.cli_tools.VersionInHelpParser.dests_by_subparser",
    "وبيكويرج_كلي_تولس_فيرسيون_ين_هيلب_بارسير_سوبارسيرس": "ubiquerg.cli_tools.VersionInHelpParser.subparsers",
    "وبيكويرج_كلي_تولس_فيرسيون_ين_هيلب_بارسير_سوبريس_ديفاولتس": "ubiquerg.cli_tools.VersionInHelpParser.suppress_defaults",
    "وبيكويرج_كلي_تولس_فيرسيون_ين_هيلب_بارسير_سوبكوماندس": "ubiquerg.cli_tools.VersionInHelpParser.subcommands",
    "وبيكويرج_كلي_تولس_فيرسيون_ين_هيلب_بارسير_فورمات_هيلب": "ubiquerg.cli_tools.VersionInHelpParser.format_help",
    "وبيكويرج_كلي_تولس_كونفيرت_قيمة": "ubiquerg.cli_tools.convert_value",
    "وبيكويرج_كلي_تولس_كويري_يس_نو": "ubiquerg.cli_tools.query_yes_no",
    "وبيكويرج_كوليكتيون_ديب_حدّث": "ubiquerg.collection.deep_update",
    "وبيكويرج_كوليكتيون_مجموعة_القوى": "ubiquerg.collection.powerset",
    "وبيكويرج_كوليكتيون_ميرج_ديكتس": "ubiquerg.collection.merge_dicts",
    "وبيكويرج_كوليكتيون_هل_كوليكتيون_ليك": "ubiquerg.collection.is_collection_like",
    "وبيكويرج_كوليكتيون_ونيقيفي": "ubiquerg.collection.uniqify",
    "وبيكويرج_ملف_لوكينج_اقرأ_قفل": "ubiquerg.file_locking.read_lock",
    "وبيكويرج_ملف_لوكينج_اكتب_قفل": "ubiquerg.file_locking.write_lock",
    "وبيكويرج_ملف_لوكينج_انتظار_فور_لوكس": "ubiquerg.file_locking.wait_for_locks",
    "وبيكويرج_ملف_لوكينج_ثري_لوكير": "ubiquerg.file_locking.ThreeLocker",
    "وبيكويرج_ملف_لوكينج_ثري_لوكير_إنشاء_اقرأ_قفل": "ubiquerg.file_locking.ThreeLocker.create_read_lock",
    "وبيكويرج_ملف_لوكينج_ثري_لوكير_إنشاء_اكتب_قفل": "ubiquerg.file_locking.ThreeLocker.create_write_lock",
    "وبيكويرج_ملف_لوكينج_ثري_لوكير_اقرأ_قفل": "ubiquerg.file_locking.ThreeLocker.read_lock",
    "وبيكويرج_ملف_لوكينج_ثري_لوكير_اقرأ_ونلوك": "ubiquerg.file_locking.ThreeLocker.read_unlock",
    "وبيكويرج_ملف_لوكينج_ثري_لوكير_اكتب_قفل": "ubiquerg.file_locking.ThreeLocker.write_lock",
    "وبيكويرج_ملف_لوكينج_ثري_لوكير_اكتب_ونلوك": "ubiquerg.file_locking.ThreeLocker.write_unlock",
    "وبيكويرج_ملف_لوكينج_ثري_لوكير_ضبط_ملف_مسار": "ubiquerg.file_locking.ThreeLocker.set_file_path",
    "وبيكويرج_ملف_لوكينج_لوكيد_اقرأ_ملف": "ubiquerg.file_locking.locked_read_file",
    "وبيكويرج_ملف_لوكينج_ماك_كل_قفل_باثس": "ubiquerg.file_locking.make_all_lock_paths",
    "وبيكويرج_ملف_لوكينج_واحد_لوكير": "ubiquerg.file_locking.OneLocker",
    "وبيكويرج_ملف_لوكينج_واحد_لوكير_اقرأ_قفل": "ubiquerg.file_locking.OneLocker.read_lock",
    "وبيكويرج_ملف_لوكينج_واحد_لوكير_اقرأ_ونلوك": "ubiquerg.file_locking.OneLocker.read_unlock",
    "وبيكويرج_ملف_لوكينج_واحد_لوكير_اكتب_قفل": "ubiquerg.file_locking.OneLocker.write_lock",
    "وبيكويرج_ملف_لوكينج_واحد_لوكير_اكتب_ونلوك": "ubiquerg.file_locking.OneLocker.write_unlock",
    "وبيكويرج_ملف_لوكينج_واحد_لوكير_ضبط_ملف_مسار": "ubiquerg.file_locking.OneLocker.set_file_path",
    "وبيكويرج_ملف_لوكينج_ينسور_اكتب_اكسيس": "ubiquerg.file_locking.ensure_write_access",
    "وبيكويرج_ملف_لوكينج_ينسور_لوكيد": "ubiquerg.file_locking.ensure_locked",
    "وبيكويرج_وقت_بارس_فرق_زمني": "ubiquerg.time.parse_timedelta",
    "وبيكويرج_ويب_هل_ورل": "ubiquerg.web.is_url",
    "وبيكويرج_ويب_يملك_ستشيم": "ubiquerg.web.has_scheme",
    "وبيكويرج_ينفيرونمينت_تمب_ينف": "ubiquerg.environment.TmpEnv",
}

UBIQUERG_CONSTS = {
    "وبيكويرج_READ": "ubiquerg.READ",
    "وبيكويرج_WRITE": "ubiquerg.WRITE",
    "وبيكويرج_فيليس_LOCK_بريفيكس": "ubiquerg.files.LOCK_PREFIX",
    "وبيكويرج_كلي_تولس_سوبريس": "ubiquerg.cli_tools.SUPPRESS",
    "وبيكويرج_ملف_لوكينج_LOCK_بريفيكس": "ubiquerg.file_locking.LOCK_PREFIX",
    "وبيكويرج_ملف_لوكينج_PID": "ubiquerg.file_locking.PID",
    "وبيكويرج_ملف_لوكينج_READ": "ubiquerg.file_locking.READ",
    "وبيكويرج_ملف_لوكينج_READ_GLOB": "ubiquerg.file_locking.READ_GLOB",
    "وبيكويرج_ملف_لوكينج_WRITE": "ubiquerg.file_locking.WRITE",
    "وبيكويرج_ملف_لوكينج_سيجتيرم": "ubiquerg.file_locking.SIGTERM",
    "وبيكويرج_ملف_لوكينج_سيجينت": "ubiquerg.file_locking.SIGINT",
    "وبيكويرج_ملف_لوكينج_ونيفيرسال": "ubiquerg.file_locking.UNIVERSAL",
}

IMPORT_MODULES = ['ubiquerg', 'ubiquerg.cli_tools', 'ubiquerg.collection', 'ubiquerg.environment', 'ubiquerg.file_locking', 'ubiquerg.files', 'ubiquerg.paths', 'ubiquerg.system', 'ubiquerg.time', 'ubiquerg.web']
IMPORT_CHECK = r"(?<![\w.])(?:ubiquerg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UBIQUERG_HELP = [
    "# ubiquerg - مكتبة ubiquerg للغة APL",
]

_UBIQUERG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ubiquerg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UBIQUERG_CONSTS:
        return UBIQUERG_CONSTS[word]
    if word in UBIQUERG_FUNCS:
        return UBIQUERG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UBIQUERG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UBIQUERG_TOKEN.sub(_ubiquerg_replace, text)
