"""مولّد تلقائياً — مكتبة stdeb لـ APL.

مكتبة stdeb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية stdeb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STDEB_FUNCS = {
    "ستديب_بيبي_سيمبل_بي_PI_كلينت": "stdeb.pypi_simple.PyPIClient",
    "ستديب_بيبي_سيمبل_بي_PI_كلينت_دونلود_ورل": "stdeb.pypi_simple.PyPIClient.download_url",
    "ستديب_بيبي_سيمبل_بي_PI_كلينت_ريليس_فيرسيون": "stdeb.pypi_simple.PyPIClient.release_version",
    "ستديب_بيبي_سيمبل_بي_PI_كلينت_ريليس_فيرسيونس": "stdeb.pypi_simple.PyPIClient.release_versions",
    "ستديب_بيبي_سيمبل_نورماليز_باكاج_اسم": "stdeb.pypi_simple.normalize_package_name",
    "ستديب_ترانسبورت_ريكويستس_ترانسبورت": "stdeb.transport.RequestsTransport",
    "ستديب_ترانسبورت_ريكويستس_ترانسبورت_بارس_ريسبونس": "stdeb.transport.RequestsTransport.parse_response",
    "ستديب_ترانسبورت_ريكويستس_ترانسبورت_ريكويست": "stdeb.transport.RequestsTransport.request",
    "ستديب_دونلودير_جد_تار_جز": "stdeb.downloader.find_tar_gz",
    "ستديب_دونلودير_جلب_ساورك_تاربال": "stdeb.downloader.get_source_tarball",
    "ستديب_دونلودير_مد_5_مجموع": "stdeb.downloader.md5sum",
    "ستديب_كوماند_بديست_ديب_بديست_ديب": "stdeb.command.bdist_deb.bdist_deb",
    "ستديب_كوماند_بديست_ديب_بديست_ديب_شغّل": "stdeb.command.bdist_deb.bdist_deb.run",
    "ستديب_كوماند_بديست_ديب_بديست_ديب_فيناليز_خيارات": "stdeb.command.bdist_deb.bdist_deb.finalize_options",
    "ستديب_كوماند_بديست_ديب_بديست_ديب_ينيتياليز_خيارات": "stdeb.command.bdist_deb.bdist_deb.initialize_options",
    "ستديب_كوماند_ديبيانيز_ديبيانيز": "stdeb.command.debianize.debianize",
    "ستديب_كوماند_ديبيانيز_ديبيانيز_شغّل": "stdeb.command.debianize.debianize.run",
    "ستديب_كوماند_سديست_دسك_سديست_دسك": "stdeb.command.sdist_dsc.sdist_dsc",
    "ستديب_كوماند_سديست_دسك_سديست_دسك_شغّل": "stdeb.command.sdist_dsc.sdist_dsc.run",
    "ستديب_كوماند_سديست_دسك_سديست_دسك_ينيتياليز_خيارات": "stdeb.command.sdist_dsc.sdist_dsc.initialize_options",
    "ستديب_كوماند_كومون_كومون_ديبيان_باكاج_كوماند": "stdeb.command.common.common_debian_package_command",
    "ستديب_كوماند_كومون_كومون_ديبيان_باكاج_كوماند_جلب_ديبينفو": "stdeb.command.common.common_debian_package_command.get_debinfo",
    "ستديب_كوماند_كومون_كومون_ديبيان_باكاج_كوماند_فيناليز_خيارات": "stdeb.command.common.common_debian_package_command.finalize_options",
    "ستديب_كوماند_كومون_كومون_ديبيان_باكاج_كوماند_ينيتياليز_خيارات": "stdeb.command.common.common_debian_package_command.initialize_options",
    "ستديب_كوماند_ينستال_ديب_ينستال_ديب": "stdeb.command.install_deb.install_deb",
    "ستديب_كوماند_ينستال_ديب_ينستال_ديب_شغّل": "stdeb.command.install_deb.install_deb.run",
    "ستديب_كوماند_ينستال_ديب_ينستال_ديب_فيناليز_خيارات": "stdeb.command.install_deb.install_deb.finalize_options",
    "ستديب_كوماند_ينستال_ديب_ينستال_ديب_ينيتياليز_خيارات": "stdeb.command.install_deb.install_deb.initialize_options",
    "ستديب_وتيل_ابت_ذاكرة_مؤقتة_معلومات": "stdeb.util.apt_cache_info",
    "ستديب_وتيل_ابلي_باتش": "stdeb.util.apply_patch",
    "ستديب_وتيل_بارس_فال": "stdeb.util.parse_val",
    "ستديب_وتيل_بارس_فالس": "stdeb.util.parse_vals",
    "ستديب_وتيل_بروسيس_كوماند": "stdeb.util.process_command",
    "ستديب_وتيل_بويلد_دسك": "stdeb.util.build_dsc",
    "ستديب_وتيل_تشيك_استدعاء": "stdeb.util.check_call",
    "ستديب_وتيل_تشيك_كفج_فيليس": "stdeb.util.check_cfg_files",
    "ستديب_وتيل_جلب_تاريخ_822": "stdeb.util.get_date_822",
    "ستديب_وتيل_جلب_ديب_ديبيندس_فروم_سيتوبتولس_ريكويريس": "stdeb.util.get_deb_depends_from_setuptools_requires",
    "ستديب_وتيل_جلب_فيرسيون_نص": "stdeb.util.get_version_str",
    "ستديب_وتيل_جلب_كمد_ستداوت": "stdeb.util.get_cmd_stdout",
    "ستديب_وتيل_حمّل_مودول": "stdeb.util.load_module",
    "ستديب_وتيل_دبكج_بويلدباكاج": "stdeb.util.dpkg_buildpackage",
    "ستديب_وتيل_دبكج_ساورك": "stdeb.util.dpkg_source",
    "ستديب_وتيل_دبكج_كومبار_فيرسيونس": "stdeb.util.dpkg_compare_versions",
    "ستديب_وتيل_ديبيان_معلومات": "stdeb.util.DebianInfo",
    "ستديب_وتيل_ديبيانيز_اسم": "stdeb.util.debianize_name",
    "ستديب_وتيل_ديبيانيز_فيرسيون": "stdeb.util.debianize_version",
    "ستديب_وتيل_ريباك_تاربال_ويث_ديبيانيزيد_ديرنام": "stdeb.util.repack_tarball_with_debianized_dirname",
    "ستديب_وتيل_ريكورسيف_هاردلينك": "stdeb.util.recursive_hardlink",
    "ستديب_وتيل_ساورك_ديبيانيز_اسم": "stdeb.util.source_debianize_name",
    "ستديب_وتيل_كاليد_بروسيس_خطأ": "stdeb.util.CalledProcessError",
    "ستديب_وتيل_كانت_ساتيسفي_ريكويريمينت": "stdeb.util.CantSatisfyRequirement",
    "ستديب_وتيل_ماك_تاربال": "stdeb.util.make_tarball",
    "ستديب_وتيل_نوت_جيفين": "stdeb.util.NotGiven",
    "ستديب_وتيل_يكسباند_اضمم": "stdeb.util.expand_zip",
    "ستديب_وتيل_يكسباند_تاربال": "stdeb.util.expand_tarball",
    "ستديب_وتيل_يكسباند_سديست_ملف": "stdeb.util.expand_sdist_file",
}

STDEB_CONSTS = {
    "ستديب_بيبي_سيمبل_USER_AGENT": "stdeb.pypi_simple.USER_AGENT",
    "ستديب_دونلودير_USER_AGENT": "stdeb.downloader.USER_AGENT",
    "ستديب_كوماند_كومون_DH_افتراضي_VERS": "stdeb.command.common.DH_DEFAULT_VERS",
    "ستديب_وتيل_DH_MIN_VERS": "stdeb.util.DH_MIN_VERS",
    "ستديب_وتيل_DH_افتراضي_VERS": "stdeb.util.DH_DEFAULT_VERS",
    "ستديب_وتيل_RULES_MAIN": "stdeb.util.RULES_MAIN",
    "ستديب_وتيل_RULES_بيناري_ALL_تارجيت": "stdeb.util.RULES_BINARY_ALL_TARGET",
    "ستديب_وتيل_RULES_بيناري_ARCH_تارجيت": "stdeb.util.RULES_BINARY_ARCH_TARGET",
    "ستديب_وتيل_RULES_بيناري_INDEP_تارجيت": "stdeb.util.RULES_BINARY_INDEP_TARGET",
    "ستديب_وتيل_RULES_بيناري_تارجيت": "stdeb.util.RULES_BINARY_TARGET",
    "ستديب_وتيل_RULES_وفيريد_BUILD_تارجيت": "stdeb.util.RULES_OVERRIDE_BUILD_TARGET",
    "ستديب_وتيل_RULES_وفيريد_BUILD_تارجيت_PY2": "stdeb.util.RULES_OVERRIDE_BUILD_TARGET_PY2",
    "ستديب_وتيل_RULES_وفيريد_BUILD_تارجيت_PY3": "stdeb.util.RULES_OVERRIDE_BUILD_TARGET_PY3",
    "ستديب_وتيل_RULES_وفيريد_CLEAN_تارجيت": "stdeb.util.RULES_OVERRIDE_CLEAN_TARGET",
    "ستديب_وتيل_RULES_وفيريد_CLEAN_تارجيت_PY2": "stdeb.util.RULES_OVERRIDE_CLEAN_TARGET_PY2",
    "ستديب_وتيل_RULES_وفيريد_CLEAN_تارجيت_PY3": "stdeb.util.RULES_OVERRIDE_CLEAN_TARGET_PY3",
    "ستديب_وتيل_RULES_وفيريد_DH_فيرتوالينف_PY2": "stdeb.util.RULES_OVERRIDE_DH_VIRTUALENV_PY2",
    "ستديب_وتيل_RULES_وفيريد_DH_فيرتوالينف_PY3": "stdeb.util.RULES_OVERRIDE_DH_VIRTUALENV_PY3",
    "ستديب_وتيل_RULES_وفيريد_بيثون2": "stdeb.util.RULES_OVERRIDE_PYTHON2",
    "ستديب_وتيل_RULES_وفيريد_بيثون3": "stdeb.util.RULES_OVERRIDE_PYTHON3",
    "ستديب_وتيل_RULES_وفيريد_ينستال_تارجيت": "stdeb.util.RULES_OVERRIDE_INSTALL_TARGET",
    "ستديب_وتيل_RULES_وفيريد_ينستال_تارجيت_PY2": "stdeb.util.RULES_OVERRIDE_INSTALL_TARGET_PY2",
    "ستديب_وتيل_RULES_وفيريد_ينستال_تارجيت_PY3": "stdeb.util.RULES_OVERRIDE_INSTALL_TARGET_PY3",
    "ستديب_وتيل_بيثون3_ALL_MIN_VERS": "stdeb.util.PYTHON3_ALL_MIN_VERS",
    "ستديب_وتيل_بيثون_ALL_MIN_VERS": "stdeb.util.PYTHON_ALL_MIN_VERS",
    "ستديب_وتيل_تشانجيلوج_FILE": "stdeb.util.CHANGELOG_FILE",
    "ستديب_وتيل_تشانجيلوج_PY2_ديستنام": "stdeb.util.CHANGELOG_PY2_DISTNAME",
    "ستديب_وتيل_تشانجيلوج_PY3_ديستنام": "stdeb.util.CHANGELOG_PY3_DISTNAME",
    "ستديب_وتيل_كونترول_FILE": "stdeb.util.CONTROL_FILE",
    "ستديب_وتيل_كونترول_PY2_ستانزا": "stdeb.util.CONTROL_PY2_STANZA",
    "ستديب_وتيل_كونترول_PY3_ستانزا": "stdeb.util.CONTROL_PY3_STANZA",
}

IMPORT_MODULES = ['stdeb', 'stdeb.command.bdist_deb', 'stdeb.command.common', 'stdeb.command.debianize', 'stdeb.command.install_deb', 'stdeb.command.sdist_dsc', 'stdeb.downloader', 'stdeb.pypi_simple', 'stdeb.transport', 'stdeb.util']
IMPORT_CHECK = r"(?<![\w.])(?:stdeb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STDEB_HELP = [
    "# stdeb - مكتبة stdeb للغة APL",
]

_STDEB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _stdeb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STDEB_CONSTS:
        return STDEB_CONSTS[word]
    if word in STDEB_FUNCS:
        return STDEB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STDEB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STDEB_TOKEN.sub(_stdeb_replace, text)
