"""مولّد تلقائياً — مكتبة libadvian لـ APL.

مكتبة libadvian للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية libadvian، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LIBADVIAN_FUNCS = {
    "ليبادفيان_بينباكيرس_ب_64_إلى_ويد": "libadvian.binpackers.b64_to_uuid",
    "ليبادفيان_بينباكيرس_ويد_إلى_ب_64": "libadvian.binpackers.uuid_to_b64",
    "ليبادفيان_بينباكيرس_ينسور_نص": "libadvian.binpackers.ensure_str",
    "ليبادفيان_بينباكيرس_ينسور_نص_قائمة": "libadvian.binpackers.ensure_str_list",
    "ليبادفيان_بينباكيرس_ينسور_وتف_8": "libadvian.binpackers.ensure_utf8",
    "ليبادفيان_بينباكيرس_ينسور_وتف_8_قائمة": "libadvian.binpackers.ensure_utf8_list",
    "ليبادفيان_تاسكس_تاسك_ماستير": "libadvian.tasks.TaskMaster",
    "ليبادفيان_تاسكس_تاسك_ماستير_إنشاء_تاسك": "libadvian.tasks.TaskMaster.create_task",
    "ليبادفيان_تاسكس_تاسك_ماستير_إيقاف_تاسك_جراسيفول": "libadvian.tasks.TaskMaster.stop_task_graceful",
    "ليبادفيان_تاسكس_تاسك_ماستير_إيقاف_لينجيرينج_تاسكس": "libadvian.tasks.TaskMaster.stop_lingering_tasks",
    "ليبادفيان_تاسكس_تاسك_ماستير_إيقاف_ناميد_تاسك_جراسيفول": "libadvian.tasks.TaskMaster.stop_named_task_graceful",
    "ليبادفيان_تاسكس_تاسك_ماستير_انتظار_كل": "libadvian.tasks.TaskMaster.wait_all",
    "ليبادفيان_تاسكس_تاسك_ماستير_انتظار_كورينت": "libadvian.tasks.TaskMaster.wait_current",
    "ليبادفيان_تاسكس_تاسك_ماستير_سينجليتون": "libadvian.tasks.TaskMaster.singleton",
    "ليبادفيان_تاسكس_تاسك_ماستير_يكسيستس": "libadvian.tasks.TaskMaster.exists",
    "ليبادفيان_تسجيل_كومون_أضف_يكستراس_صفّي": "libadvian.logging.common.AddExtrasFilter",
    "ليبادفيان_تسجيل_كومون_أضف_يكستراس_صفّي_صفّي": "libadvian.logging.common.AddExtrasFilter.filter",
    "ليبادفيان_تسجيل_كومون_سجل_ميتريكس": "libadvian.logging.common.log_metrics",
    "ليبادفيان_تسجيل_كومون_وتسيسو_فورماتير": "libadvian.logging.common.UTCISOFormatter",
    "ليبادفيان_تسجيل_كومون_وتسيسو_فورماتير_فورمات_وقت": "libadvian.logging.common.UTCISOFormatter.formatTime",
    "ليبادفيان_تسجيل_كومون_وتسيسو_فورماتير_كونفيرتير": "libadvian.logging.common.UTCISOFormatter.converter",
    "ليبادفيان_تسجيل_ينيت_تسجيل": "libadvian.logging.init_logging",
    "ليبادفيان_تكرار_مقطّع": "libadvian.iter.chunked",
    "ليبادفيان_تيسثيلبيرس_بوست_يتشو_هاندلير": "libadvian.testhelpers.PostEchoHandler",
    "ليبادفيان_تيسثيلبيرس_بوست_يتشو_هاندلير_دو_GET": "libadvian.testhelpers.PostEchoHandler.do_GET",
    "ليبادفيان_تيسثيلبيرس_بوست_يتشو_هاندلير_دو_POST": "libadvian.testhelpers.PostEchoHandler.do_POST",
    "ليبادفيان_تيسثيلبيرس_بوست_يتشو_هاندلير_سجل_ميساج": "libadvian.testhelpers.PostEchoHandler.log_message",
    "ليبادفيان_كلاسلودير_جلب_كلاس": "libadvian.classloader.get_class",
    "ليبادفيان_كلاسلودير_جلب_ينستانك": "libadvian.classloader.get_instance",
    "ليبادفيان_هاشينغيلبيرس_فروزينديكت": "libadvian.hashinghelpers.frozendict",
    "ليبادفيان_هاشينغيلبيرس_فروزينديكت_ينكودير": "libadvian.hashinghelpers.FrozendictEncoder",
    "ليبادفيان_هاشينغيلبيرس_فروزينديكت_ينكودير_افتراضي": "libadvian.hashinghelpers.FrozendictEncoder.default",
    "ليبادفيان_هاشينغيلبيرس_فورجيفينج_ينكودير": "libadvian.hashinghelpers.ForgivingEncoder",
    "ليبادفيان_هاشينغيلبيرس_فورجيفينج_ينكودير_افتراضي": "libadvian.hashinghelpers.ForgivingEncoder.default",
    "ليبادفيان_هاشينغيلبيرس_يموبيليز": "libadvian.hashinghelpers.immobilize",
    "ليبادفيان_هاشينغيلبيرس_يموبيليز_خطأ": "libadvian.hashinghelpers.ImmobilizeError",
}

LIBADVIAN_CONSTS = {
    "ليبادفيان_تسجيل_افتراضي_LOG_فورمات": "libadvian.logging.DEFAULT_LOG_FORMAT",
    "ليبادفيان_تسجيل_كومون_افتراضي_LOG_فورمات": "libadvian.logging.common.DEFAULT_LOG_FORMAT",
    "ليبادفيان_تيسثيلبيرس_عشوائي_PORT": "libadvian.testhelpers.RANDOM_PORT",
    "ليبادفيان_هاشينغيلبيرس_فروزينديكت_DUMMY": "libadvian.hashinghelpers.FROZENDICT_DUMMY",
}

IMPORT_MODULES = ['libadvian', 'libadvian.binpackers', 'libadvian.classloader', 'libadvian.hashinghelpers', 'libadvian.iter', 'libadvian.logging', 'libadvian.logging.common', 'libadvian.tasks', 'libadvian.testhelpers']
IMPORT_CHECK = r"(?<![\w.])(?:libadvian)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LIBADVIAN_HELP = [
    "# libadvian - مكتبة libadvian للغة APL",
]

_LIBADVIAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _libadvian_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LIBADVIAN_CONSTS:
        return LIBADVIAN_CONSTS[word]
    if word in LIBADVIAN_FUNCS:
        return LIBADVIAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LIBADVIAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LIBADVIAN_TOKEN.sub(_libadvian_replace, text)
