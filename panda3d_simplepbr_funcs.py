"""مولّد تلقائياً — مكتبة panda3d_simplepbr لـ APL.

مكتبة simplepbr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية simplepbr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PANDA3D_SIMPLEPBR_FUNCS = {
    "سيمبليبر_أضف_برك_فيلدس": "simplepbr.add_prc_fields",
    "سيمبليبر_بيبيلين": "simplepbr.Pipeline",
    "سيمبليبر_بيبيلين_جلب_كل_كاستيرس": "simplepbr.Pipeline.get_all_casters",
    "سيمبليبر_بيبيلين_فيريفي_شاديرس": "simplepbr.Pipeline.verify_shaders",
    "سيمبليبر_تسجيل_جلب": "simplepbr.logging.get",
    "سيمبليبر_تسجيل_معلومات": "simplepbr.logging.info",
    "سيمبليبر_تسجيل_وارنينج": "simplepbr.logging.warning",
    "سيمبليبر_هدر_2_ينف_مين": "simplepbr.hdr2env.main",
    "سيمبليبر_وتيلس_حمّل_سدر_لوت": "simplepbr.utils.load_sdr_lut",
    "سيمبليبر_وتيلس_سدر_لوت_سكرينشوت": "simplepbr.utils.sdr_lut_screenshot",
    "سيمبليبر_وتيلس_ماك_سكيبوكس": "simplepbr.utils.make_skybox",
    "سيمبليبر_ينفبول_ينف_بول": "simplepbr.envpool.EnvPool",
    "سيمبليبر_ينفبول_ينف_بول_بتر": "simplepbr.envpool.EnvPool.ptr",
    "سيمبليبر_ينفبول_ينف_بول_حمّل": "simplepbr.envpool.EnvPool.load",
    "سيمبليبر_ينفماب_ينف_طبّق": "simplepbr.envmap.EnvMap",
    "سيمبليبر_ينفماب_ينف_طبّق_إنشاء_يمبتي": "simplepbr.envmap.EnvMap.create_empty",
    "سيمبليبر_ينفماب_ينف_طبّق_اكتب": "simplepbr.envmap.EnvMap.write",
    "سيمبليبر_ينفماب_ينف_طبّق_بريبار": "simplepbr.envmap.EnvMap.prepare",
    "سيمبليبر_ينفماب_ينف_طبّق_فروم_ملف_مسار": "simplepbr.envmap.EnvMap.from_file_path",
}

PANDA3D_SIMPLEPBR_CONSTS = {
    "سيمبليبر_هدر_2_ينف_افتراضي_بريفيلتيريد_SIZE": "simplepbr.hdr2env.DEFAULT_PREFILTERED_SIZE",
    "سيمبليبر_هدر_2_ينف_افتراضي_بريفيلتيريد_سامبليس": "simplepbr.hdr2env.DEFAULT_PREFILTERED_SAMPLES",
    "سيمبليبر_ينفبول_افتراضي_بريفيلتيريد_SIZE": "simplepbr.envpool.DEFAULT_PREFILTERED_SIZE",
    "سيمبليبر_ينفبول_افتراضي_بريفيلتيريد_سامبليس": "simplepbr.envpool.DEFAULT_PREFILTERED_SAMPLES",
    "سيمبليبر_ينفماب_افتراضي_بريفيلتيريد_SIZE": "simplepbr.envmap.DEFAULT_PREFILTERED_SIZE",
    "سيمبليبر_ينفماب_افتراضي_بريفيلتيريد_سامبليس": "simplepbr.envmap.DEFAULT_PREFILTERED_SAMPLES",
}

IMPORT_MODULES = ['simplepbr', 'simplepbr.envmap', 'simplepbr.envpool', 'simplepbr.hdr2env', 'simplepbr.logging', 'simplepbr.utils']
IMPORT_CHECK = r"(?<![\w.])(?:simplepbr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PANDA3D_SIMPLEPBR_HELP = [
    "# panda3d_simplepbr - مكتبة simplepbr للغة APL",
]

_PANDA3D_SIMPLEPBR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _panda3d_simplepbr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PANDA3D_SIMPLEPBR_CONSTS:
        return PANDA3D_SIMPLEPBR_CONSTS[word]
    if word in PANDA3D_SIMPLEPBR_FUNCS:
        return PANDA3D_SIMPLEPBR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PANDA3D_SIMPLEPBR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PANDA3D_SIMPLEPBR_TOKEN.sub(_panda3d_simplepbr_replace, text)
