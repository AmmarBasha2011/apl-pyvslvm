"""مولّد تلقائياً — مكتبة pyvslvm لـ APL.

مكتبة pyvslvm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyvslvm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYVSLVM_FUNCS = {
    "باي_في_إس_إل_في_إم_افتح": "pyvslvm.open",
    "باي_في_إس_إل_في_إم_افتح_ملف_وبجيكت": "pyvslvm.open_file_object",
    "باي_في_إس_إل_في_إم_تشيك_فولوم_سيجناتور": "pyvslvm.check_volume_signature",
    "باي_في_إس_إل_في_إم_تشيك_فولوم_سيجناتور_ملف_وبجيكت": "pyvslvm.check_volume_signature_file_object",
    "باي_في_إس_إل_في_إم_جلب_فيرسيون": "pyvslvm.get_version",
    "باي_في_إس_إل_في_إم_ستريب": "pyvslvm.stripe",
    "باي_في_إس_إل_في_إم_ستريبيس": "pyvslvm.stripes",
    "باي_في_إس_إل_في_إم_سيجمينت": "pyvslvm.segment",
    "باي_في_إس_إل_في_إم_سيجمينتس": "pyvslvm.segments",
    "باي_في_إس_إل_في_إم_فولوم_جمّع": "pyvslvm.volume_group",
    "باي_في_إس_إل_في_إم_فولوم_جمّع_جلب_اسم": "pyvslvm.volume_group.get_name",
    "باي_في_إس_إل_في_إم_فولوم_جمّع_جلب_رقم_من_فيسيكال_فولوميس": "pyvslvm.volume_group.get_number_of_physical_volumes",
    "باي_في_إس_إل_في_إم_فولوم_جمّع_جلب_رقم_من_لوجيكال_فولوميس": "pyvslvm.volume_group.get_number_of_logical_volumes",
    "باي_في_إس_إل_في_إم_فولوم_جمّع_جلب_فيسيكال_فولوم": "pyvslvm.volume_group.get_physical_volume",
    "باي_في_إس_إل_في_إم_فولوم_جمّع_جلب_فيسيكال_فولوميس": "pyvslvm.volume_group.get_physical_volumes",
    "باي_في_إس_إل_في_إم_فولوم_جمّع_جلب_لوجيكال_فولوم": "pyvslvm.volume_group.get_logical_volume",
    "باي_في_إس_إل_في_إم_فولوم_جمّع_جلب_لوجيكال_فولوميس": "pyvslvm.volume_group.get_logical_volumes",
    "باي_في_إس_إل_في_إم_فولوم_جمّع_جلب_يدينتيفير": "pyvslvm.volume_group.get_identifier",
    "باي_في_إس_إل_في_إم_فيسيكال_فولوم": "pyvslvm.physical_volume",
    "باي_في_إس_إل_في_إم_فيسيكال_فولوم_جلب_اسم": "pyvslvm.physical_volume.get_name",
    "باي_في_إس_إل_في_إم_فيسيكال_فولوم_جلب_حجم": "pyvslvm.physical_volume.get_size",
    "باي_في_إس_إل_في_إم_فيسيكال_فولوم_جلب_ديفيك_مسار": "pyvslvm.physical_volume.get_device_path",
    "باي_في_إس_إل_في_إم_فيسيكال_فولوم_جلب_يدينتيفير": "pyvslvm.physical_volume.get_identifier",
    "باي_في_إس_إل_في_إم_فيسيكال_فولوميس": "pyvslvm.physical_volumes",
    "باي_في_إس_إل_في_إم_لوجيكال_فولوم": "pyvslvm.logical_volume",
    "باي_في_إس_إل_في_إم_لوجيكال_فولوم_ابحث": "pyvslvm.logical_volume.seek",
    "باي_في_إس_إل_في_إم_لوجيكال_فولوم_ابحث_وفسيت": "pyvslvm.logical_volume.seek_offset",
    "باي_في_إس_إل_في_إم_لوجيكال_فولوم_اقرأ": "pyvslvm.logical_volume.read",
    "باي_في_إس_إل_في_إم_لوجيكال_فولوم_اقرأ_بوفير": "pyvslvm.logical_volume.read_buffer",
    "باي_في_إس_إل_في_إم_لوجيكال_فولوم_اقرأ_بوفير_عند_وفسيت": "pyvslvm.logical_volume.read_buffer_at_offset",
    "باي_في_إس_إل_في_إم_لوجيكال_فولوم_تيل": "pyvslvm.logical_volume.tell",
    "باي_في_إس_إل_في_إم_لوجيكال_فولوم_جلب_اسم": "pyvslvm.logical_volume.get_name",
    "باي_في_إس_إل_في_إم_لوجيكال_فولوم_جلب_حجم": "pyvslvm.logical_volume.get_size",
    "باي_في_إس_إل_في_إم_لوجيكال_فولوم_جلب_رقم_من_سيجمينتس": "pyvslvm.logical_volume.get_number_of_segments",
    "باي_في_إس_إل_في_إم_لوجيكال_فولوم_جلب_سيجمينت": "pyvslvm.logical_volume.get_segment",
    "باي_في_إس_إل_في_إم_لوجيكال_فولوم_جلب_سيجمينتس": "pyvslvm.logical_volume.get_segments",
    "باي_في_إس_إل_في_إم_لوجيكال_فولوم_جلب_وفسيت": "pyvslvm.logical_volume.get_offset",
    "باي_في_إس_إل_في_إم_لوجيكال_فولوم_جلب_يدينتيفير": "pyvslvm.logical_volume.get_identifier",
    "باي_في_إس_إل_في_إم_لوجيكال_فولوميس": "pyvslvm.logical_volumes",
    "باي_في_إس_إل_في_إم_هاندل": "pyvslvm.handle",
    "باي_في_إس_إل_في_إم_هاندل_أغلق": "pyvslvm.handle.close",
    "باي_في_إس_إل_في_إم_هاندل_افتح": "pyvslvm.handle.open",
    "باي_في_إس_إل_في_إم_هاندل_افتح_فيسيكال_فولوم_فيليس": "pyvslvm.handle.open_physical_volume_files",
    "باي_في_إس_إل_في_إم_هاندل_افتح_فيسيكال_فولوم_فيليس_اس_ملف_وبجيكتس": "pyvslvm.handle.open_physical_volume_files_as_file_objects",
    "باي_في_إس_إل_في_إم_هاندل_افتح_ملف_وبجيكت": "pyvslvm.handle.open_file_object",
    "باي_في_إس_إل_في_إم_هاندل_جلب_فولوم_جمّع": "pyvslvm.handle.get_volume_group",
    "باي_في_إس_إل_في_إم_هاندل_سيجنال_ابورت": "pyvslvm.handle.signal_abort",
}

PYVSLVM_CONSTS = {
}

IMPORT_MODULES = ['pyvslvm']
IMPORT_CHECK = r"(?<![\w.])(?:pyvslvm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYVSLVM_HELP = [
    "# pyvslvm - مكتبة pyvslvm للغة APL",
]

_PYVSLVM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyvslvm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYVSLVM_CONSTS:
        return PYVSLVM_CONSTS[word]
    if word in PYVSLVM_FUNCS:
        return PYVSLVM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYVSLVM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYVSLVM_TOKEN.sub(_pyvslvm_replace, text)
