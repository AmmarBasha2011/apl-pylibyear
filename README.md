# مكتبة pylibyear للغة APL

مكتبة libyear للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `libyear`.

## التثبيت

```
عمار مكتبة تحميل pylibyear
```

أو من داخل مشروعك:

```apl
استورد libyear
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `libyear`، فلازم تكون متسطبة:

```
pip install pylibyear
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 20، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليبير_بيبي_جلب_بيبي_بيانات` | `libyear.pypi.get_pypi_data` | دالة |
| `ليبير_بيبي_جلب_فيرسيون` | `libyear.pypi.get_version` | دالة |
| `ليبير_بيبي_جلب_فيرسيون_ريليس_داتيس` | `libyear.pypi.get_version_release_dates` | دالة |
| `ليبير_بيبي_جلب_ليب_أيام` | `libyear.pypi.get_lib_days` | دالة |
| `ليبير_بيبي_جلب_نو_من_ريليسيس` | `libyear.pypi.get_no_of_releases` | دالة |
| `ليبير_بيبي_كلين_فيرسيون` | `libyear.pypi.clean_version` | دالة |
| `ليبير_تومل_حمّل_ريكويريمينتس_فروم_تومل` | `libyear.toml.load_requirements_from_toml` | دالة |
| `ليبير_ريسولتس_ريسولتس` | `libyear.results.Results` | دالة |
| `ليبير_ريسولتس_ريسولتس_إلى_جسون` | `libyear.results.results_to_json` | دالة |
| `ليبير_ريسولتس_ريسولتس_إلى_ستداوت` | `libyear.results.results_to_stdout` | دالة |
| `ليبير_ريسولتس_كالكولات_ريسولتس` | `libyear.results.calculate_results` | دالة |
| `ليبير_مين_تومل` | `libyear.main.toml` | دالة |
| `ليبير_مين_ريندير_ريسولتس` | `libyear.main.render_results` | دالة |
| `ليبير_مين_فيرسيون_رد_نداء` | `libyear.main.version_callback` | دالة |
| `ليبير_مين_مين` | `libyear.main.main` | دالة |
| `ليبير_مين_نص` | `libyear.main.text` | دالة |
| `ليبير_وتيلس_جلب_ريكويريمينت_اسم_اند_فيرسيون` | `libyear.utils.get_requirement_name_and_version` | دالة |
| `ليبير_وتيلس_حمّل_ريكويريمينتس` | `libyear.utils.load_requirements` | دالة |
| `ليبير_وتيلس_فاليدات_ملف_مسار` | `libyear.utils.validate_file_path` | دالة |
| `ليبير_وتيلس_هل_ريكويريمينت` | `libyear.utils.is_requirement` | دالة |
| `ليبير_وتيلس_ريكويريمينت_NAME_RE` | `libyear.utils.REQUIREMENT_NAME_RE` | ثابت |
| `ليبير_وتيلس_ريكويريمينت_فيرسيون_LTE_RE` | `libyear.utils.REQUIREMENT_VERSION_LTE_RE` | ثابت |
| `ليبير_وتيلس_ريكويريمينت_فيرسيون_LT_RE` | `libyear.utils.REQUIREMENT_VERSION_LT_RE` | ثابت |
