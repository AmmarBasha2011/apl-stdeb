Last updated: 2026-12-16

# مكتبة stdeb للغة APL

مكتبة stdeb للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `stdeb`.

## التثبيت

```
عمار مكتبة تحميل stdeb
```

أو من داخل مشروعك:

```apl
استورد stdeb
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `stdeb`، فلازم تكون متسطبة:

```
pip install stdeb
```

## الكلمات اللي بتضيفها

**88 عنصراً عربياً** (الدوال: 57، الثوابت: 31).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ستديب_بيبي_سيمبل_بي_PI_كلينت` | `stdeb.pypi_simple.PyPIClient` | دالة |
| `ستديب_بيبي_سيمبل_بي_PI_كلينت_دونلود_ورل` | `stdeb.pypi_simple.PyPIClient.download_url` | دالة |
| `ستديب_بيبي_سيمبل_بي_PI_كلينت_ريليس_فيرسيون` | `stdeb.pypi_simple.PyPIClient.release_version` | دالة |
| `ستديب_بيبي_سيمبل_بي_PI_كلينت_ريليس_فيرسيونس` | `stdeb.pypi_simple.PyPIClient.release_versions` | دالة |
| `ستديب_بيبي_سيمبل_نورماليز_باكاج_اسم` | `stdeb.pypi_simple.normalize_package_name` | دالة |
| `ستديب_ترانسبورت_ريكويستس_ترانسبورت` | `stdeb.transport.RequestsTransport` | دالة |
| `ستديب_ترانسبورت_ريكويستس_ترانسبورت_بارس_ريسبونس` | `stdeb.transport.RequestsTransport.parse_response` | دالة |
| `ستديب_ترانسبورت_ريكويستس_ترانسبورت_ريكويست` | `stdeb.transport.RequestsTransport.request` | دالة |
| `ستديب_دونلودير_جد_تار_جز` | `stdeb.downloader.find_tar_gz` | دالة |
| `ستديب_دونلودير_جلب_ساورك_تاربال` | `stdeb.downloader.get_source_tarball` | دالة |
| `ستديب_دونلودير_مد_5_مجموع` | `stdeb.downloader.md5sum` | دالة |
| `ستديب_كوماند_بديست_ديب_بديست_ديب` | `stdeb.command.bdist_deb.bdist_deb` | دالة |
| `ستديب_كوماند_بديست_ديب_بديست_ديب_شغّل` | `stdeb.command.bdist_deb.bdist_deb.run` | دالة |
| `ستديب_كوماند_بديست_ديب_بديست_ديب_فيناليز_خيارات` | `stdeb.command.bdist_deb.bdist_deb.finalize_options` | دالة |
| `ستديب_كوماند_بديست_ديب_بديست_ديب_ينيتياليز_خيارات` | `stdeb.command.bdist_deb.bdist_deb.initialize_options` | دالة |
| `ستديب_كوماند_ديبيانيز_ديبيانيز` | `stdeb.command.debianize.debianize` | دالة |
| `ستديب_كوماند_ديبيانيز_ديبيانيز_شغّل` | `stdeb.command.debianize.debianize.run` | دالة |
| `ستديب_كوماند_سديست_دسك_سديست_دسك` | `stdeb.command.sdist_dsc.sdist_dsc` | دالة |
| `ستديب_كوماند_سديست_دسك_سديست_دسك_شغّل` | `stdeb.command.sdist_dsc.sdist_dsc.run` | دالة |
| `ستديب_كوماند_سديست_دسك_سديست_دسك_ينيتياليز_خيارات` | `stdeb.command.sdist_dsc.sdist_dsc.initialize_options` | دالة |
| `ستديب_كوماند_كومون_كومون_ديبيان_باكاج_كوماند` | `stdeb.command.common.common_debian_package_command` | دالة |
| `ستديب_كوماند_كومون_كومون_ديبيان_باكاج_كوماند_جلب_ديبينفو` | `stdeb.command.common.common_debian_package_command.get_debinfo` | دالة |
| `ستديب_كوماند_كومون_كومون_ديبيان_باكاج_كوماند_فيناليز_خيارات` | `stdeb.command.common.common_debian_package_command.finalize_options` | دالة |
| `ستديب_كوماند_كومون_كومون_ديبيان_باكاج_كوماند_ينيتياليز_خيارات` | `stdeb.command.common.common_debian_package_command.initialize_options` | دالة |
| `ستديب_كوماند_ينستال_ديب_ينستال_ديب` | `stdeb.command.install_deb.install_deb` | دالة |
| `ستديب_كوماند_ينستال_ديب_ينستال_ديب_شغّل` | `stdeb.command.install_deb.install_deb.run` | دالة |
| `ستديب_كوماند_ينستال_ديب_ينستال_ديب_فيناليز_خيارات` | `stdeb.command.install_deb.install_deb.finalize_options` | دالة |
| `ستديب_كوماند_ينستال_ديب_ينستال_ديب_ينيتياليز_خيارات` | `stdeb.command.install_deb.install_deb.initialize_options` | دالة |
| `ستديب_وتيل_ابت_ذاكرة_مؤقتة_معلومات` | `stdeb.util.apt_cache_info` | دالة |
| `ستديب_وتيل_ابلي_باتش` | `stdeb.util.apply_patch` | دالة |
| `ستديب_وتيل_بارس_فال` | `stdeb.util.parse_val` | دالة |
| `ستديب_وتيل_بارس_فالس` | `stdeb.util.parse_vals` | دالة |
| `ستديب_وتيل_بروسيس_كوماند` | `stdeb.util.process_command` | دالة |
| `ستديب_وتيل_بويلد_دسك` | `stdeb.util.build_dsc` | دالة |
| `ستديب_وتيل_تشيك_استدعاء` | `stdeb.util.check_call` | دالة |
| `ستديب_وتيل_تشيك_كفج_فيليس` | `stdeb.util.check_cfg_files` | دالة |
| `ستديب_وتيل_جلب_تاريخ_822` | `stdeb.util.get_date_822` | دالة |
| `ستديب_وتيل_جلب_ديب_ديبيندس_فروم_سيتوبتولس_ريكويريس` | `stdeb.util.get_deb_depends_from_setuptools_requires` | دالة |
| `ستديب_وتيل_جلب_فيرسيون_نص` | `stdeb.util.get_version_str` | دالة |
| `ستديب_وتيل_جلب_كمد_ستداوت` | `stdeb.util.get_cmd_stdout` | دالة |
| `ستديب_وتيل_حمّل_مودول` | `stdeb.util.load_module` | دالة |
| `ستديب_وتيل_دبكج_بويلدباكاج` | `stdeb.util.dpkg_buildpackage` | دالة |
| `ستديب_وتيل_دبكج_ساورك` | `stdeb.util.dpkg_source` | دالة |
| `ستديب_وتيل_دبكج_كومبار_فيرسيونس` | `stdeb.util.dpkg_compare_versions` | دالة |
| `ستديب_وتيل_ديبيان_معلومات` | `stdeb.util.DebianInfo` | دالة |
| `ستديب_وتيل_ديبيانيز_اسم` | `stdeb.util.debianize_name` | دالة |
| `ستديب_وتيل_ديبيانيز_فيرسيون` | `stdeb.util.debianize_version` | دالة |
| `ستديب_وتيل_ريباك_تاربال_ويث_ديبيانيزيد_ديرنام` | `stdeb.util.repack_tarball_with_debianized_dirname` | دالة |
| `ستديب_وتيل_ريكورسيف_هاردلينك` | `stdeb.util.recursive_hardlink` | دالة |
| `ستديب_وتيل_ساورك_ديبيانيز_اسم` | `stdeb.util.source_debianize_name` | دالة |
| `ستديب_وتيل_كاليد_بروسيس_خطأ` | `stdeb.util.CalledProcessError` | دالة |
| `ستديب_وتيل_كانت_ساتيسفي_ريكويريمينت` | `stdeb.util.CantSatisfyRequirement` | دالة |
| `ستديب_وتيل_ماك_تاربال` | `stdeb.util.make_tarball` | دالة |
| `ستديب_وتيل_نوت_جيفين` | `stdeb.util.NotGiven` | دالة |
| `ستديب_وتيل_يكسباند_اضمم` | `stdeb.util.expand_zip` | دالة |
| `ستديب_وتيل_يكسباند_تاربال` | `stdeb.util.expand_tarball` | دالة |
| `ستديب_وتيل_يكسباند_سديست_ملف` | `stdeb.util.expand_sdist_file` | دالة |
| `ستديب_بيبي_سيمبل_USER_AGENT` | `stdeb.pypi_simple.USER_AGENT` | ثابت |
| `ستديب_دونلودير_USER_AGENT` | `stdeb.downloader.USER_AGENT` | ثابت |
| `ستديب_كوماند_كومون_DH_افتراضي_VERS` | `stdeb.command.common.DH_DEFAULT_VERS` | ثابت |
| `ستديب_وتيل_DH_MIN_VERS` | `stdeb.util.DH_MIN_VERS` | ثابت |
| `ستديب_وتيل_DH_افتراضي_VERS` | `stdeb.util.DH_DEFAULT_VERS` | ثابت |
| `ستديب_وتيل_RULES_MAIN` | `stdeb.util.RULES_MAIN` | ثابت |
| `ستديب_وتيل_RULES_بيناري_ALL_تارجيت` | `stdeb.util.RULES_BINARY_ALL_TARGET` | ثابت |
| `ستديب_وتيل_RULES_بيناري_ARCH_تارجيت` | `stdeb.util.RULES_BINARY_ARCH_TARGET` | ثابت |
| `ستديب_وتيل_RULES_بيناري_INDEP_تارجيت` | `stdeb.util.RULES_BINARY_INDEP_TARGET` | ثابت |
| `ستديب_وتيل_RULES_بيناري_تارجيت` | `stdeb.util.RULES_BINARY_TARGET` | ثابت |
| `ستديب_وتيل_RULES_وفيريد_BUILD_تارجيت` | `stdeb.util.RULES_OVERRIDE_BUILD_TARGET` | ثابت |
| `ستديب_وتيل_RULES_وفيريد_BUILD_تارجيت_PY2` | `stdeb.util.RULES_OVERRIDE_BUILD_TARGET_PY2` | ثابت |
| `ستديب_وتيل_RULES_وفيريد_BUILD_تارجيت_PY3` | `stdeb.util.RULES_OVERRIDE_BUILD_TARGET_PY3` | ثابت |
| `ستديب_وتيل_RULES_وفيريد_CLEAN_تارجيت` | `stdeb.util.RULES_OVERRIDE_CLEAN_TARGET` | ثابت |
| `ستديب_وتيل_RULES_وفيريد_CLEAN_تارجيت_PY2` | `stdeb.util.RULES_OVERRIDE_CLEAN_TARGET_PY2` | ثابت |
| `ستديب_وتيل_RULES_وفيريد_CLEAN_تارجيت_PY3` | `stdeb.util.RULES_OVERRIDE_CLEAN_TARGET_PY3` | ثابت |
| `ستديب_وتيل_RULES_وفيريد_DH_فيرتوالينف_PY2` | `stdeb.util.RULES_OVERRIDE_DH_VIRTUALENV_PY2` | ثابت |
| `ستديب_وتيل_RULES_وفيريد_DH_فيرتوالينف_PY3` | `stdeb.util.RULES_OVERRIDE_DH_VIRTUALENV_PY3` | ثابت |
| `ستديب_وتيل_RULES_وفيريد_بيثون2` | `stdeb.util.RULES_OVERRIDE_PYTHON2` | ثابت |
| `ستديب_وتيل_RULES_وفيريد_بيثون3` | `stdeb.util.RULES_OVERRIDE_PYTHON3` | ثابت |
| `ستديب_وتيل_RULES_وفيريد_ينستال_تارجيت` | `stdeb.util.RULES_OVERRIDE_INSTALL_TARGET` | ثابت |
| `ستديب_وتيل_RULES_وفيريد_ينستال_تارجيت_PY2` | `stdeb.util.RULES_OVERRIDE_INSTALL_TARGET_PY2` | ثابت |
| `ستديب_وتيل_RULES_وفيريد_ينستال_تارجيت_PY3` | `stdeb.util.RULES_OVERRIDE_INSTALL_TARGET_PY3` | ثابت |
| `ستديب_وتيل_بيثون3_ALL_MIN_VERS` | `stdeb.util.PYTHON3_ALL_MIN_VERS` | ثابت |
| `ستديب_وتيل_بيثون_ALL_MIN_VERS` | `stdeb.util.PYTHON_ALL_MIN_VERS` | ثابت |
| `ستديب_وتيل_تشانجيلوج_FILE` | `stdeb.util.CHANGELOG_FILE` | ثابت |
| `ستديب_وتيل_تشانجيلوج_PY2_ديستنام` | `stdeb.util.CHANGELOG_PY2_DISTNAME` | ثابت |
| `ستديب_وتيل_تشانجيلوج_PY3_ديستنام` | `stdeb.util.CHANGELOG_PY3_DISTNAME` | ثابت |
| `ستديب_وتيل_كونترول_FILE` | `stdeb.util.CONTROL_FILE` | ثابت |
| `ستديب_وتيل_كونترول_PY2_ستانزا` | `stdeb.util.CONTROL_PY2_STANZA` | ثابت |
| `ستديب_وتيل_كونترول_PY3_ستانزا` | `stdeb.util.CONTROL_PY3_STANZA` | ثابت |
