Last updated: 2026-12-06

# مكتبة libadvian للغة APL

مكتبة libadvian للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `libadvian`.

## التثبيت

```
عمار مكتبة تحميل libadvian
```

أو من داخل مشروعك:

```apl
استورد libadvian
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `libadvian`، فلازم تكون متسطبة:

```
pip install libadvian
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 36، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليبادفيان_بينباكيرس_ب_64_إلى_ويد` | `libadvian.binpackers.b64_to_uuid` | دالة |
| `ليبادفيان_بينباكيرس_ويد_إلى_ب_64` | `libadvian.binpackers.uuid_to_b64` | دالة |
| `ليبادفيان_بينباكيرس_ينسور_نص` | `libadvian.binpackers.ensure_str` | دالة |
| `ليبادفيان_بينباكيرس_ينسور_نص_قائمة` | `libadvian.binpackers.ensure_str_list` | دالة |
| `ليبادفيان_بينباكيرس_ينسور_وتف_8` | `libadvian.binpackers.ensure_utf8` | دالة |
| `ليبادفيان_بينباكيرس_ينسور_وتف_8_قائمة` | `libadvian.binpackers.ensure_utf8_list` | دالة |
| `ليبادفيان_تاسكس_تاسك_ماستير` | `libadvian.tasks.TaskMaster` | دالة |
| `ليبادفيان_تاسكس_تاسك_ماستير_إنشاء_تاسك` | `libadvian.tasks.TaskMaster.create_task` | دالة |
| `ليبادفيان_تاسكس_تاسك_ماستير_إيقاف_تاسك_جراسيفول` | `libadvian.tasks.TaskMaster.stop_task_graceful` | دالة |
| `ليبادفيان_تاسكس_تاسك_ماستير_إيقاف_لينجيرينج_تاسكس` | `libadvian.tasks.TaskMaster.stop_lingering_tasks` | دالة |
| `ليبادفيان_تاسكس_تاسك_ماستير_إيقاف_ناميد_تاسك_جراسيفول` | `libadvian.tasks.TaskMaster.stop_named_task_graceful` | دالة |
| `ليبادفيان_تاسكس_تاسك_ماستير_انتظار_كل` | `libadvian.tasks.TaskMaster.wait_all` | دالة |
| `ليبادفيان_تاسكس_تاسك_ماستير_انتظار_كورينت` | `libadvian.tasks.TaskMaster.wait_current` | دالة |
| `ليبادفيان_تاسكس_تاسك_ماستير_سينجليتون` | `libadvian.tasks.TaskMaster.singleton` | دالة |
| `ليبادفيان_تاسكس_تاسك_ماستير_يكسيستس` | `libadvian.tasks.TaskMaster.exists` | دالة |
| `ليبادفيان_تسجيل_كومون_أضف_يكستراس_صفّي` | `libadvian.logging.common.AddExtrasFilter` | دالة |
| `ليبادفيان_تسجيل_كومون_أضف_يكستراس_صفّي_صفّي` | `libadvian.logging.common.AddExtrasFilter.filter` | دالة |
| `ليبادفيان_تسجيل_كومون_سجل_ميتريكس` | `libadvian.logging.common.log_metrics` | دالة |
| `ليبادفيان_تسجيل_كومون_وتسيسو_فورماتير` | `libadvian.logging.common.UTCISOFormatter` | دالة |
| `ليبادفيان_تسجيل_كومون_وتسيسو_فورماتير_فورمات_وقت` | `libadvian.logging.common.UTCISOFormatter.formatTime` | دالة |
| `ليبادفيان_تسجيل_كومون_وتسيسو_فورماتير_كونفيرتير` | `libadvian.logging.common.UTCISOFormatter.converter` | دالة |
| `ليبادفيان_تسجيل_ينيت_تسجيل` | `libadvian.logging.init_logging` | دالة |
| `ليبادفيان_تكرار_مقطّع` | `libadvian.iter.chunked` | دالة |
| `ليبادفيان_تيسثيلبيرس_بوست_يتشو_هاندلير` | `libadvian.testhelpers.PostEchoHandler` | دالة |
| `ليبادفيان_تيسثيلبيرس_بوست_يتشو_هاندلير_دو_GET` | `libadvian.testhelpers.PostEchoHandler.do_GET` | دالة |
| `ليبادفيان_تيسثيلبيرس_بوست_يتشو_هاندلير_دو_POST` | `libadvian.testhelpers.PostEchoHandler.do_POST` | دالة |
| `ليبادفيان_تيسثيلبيرس_بوست_يتشو_هاندلير_سجل_ميساج` | `libadvian.testhelpers.PostEchoHandler.log_message` | دالة |
| `ليبادفيان_كلاسلودير_جلب_كلاس` | `libadvian.classloader.get_class` | دالة |
| `ليبادفيان_كلاسلودير_جلب_ينستانك` | `libadvian.classloader.get_instance` | دالة |
| `ليبادفيان_هاشينغيلبيرس_فروزينديكت` | `libadvian.hashinghelpers.frozendict` | دالة |
| `ليبادفيان_هاشينغيلبيرس_فروزينديكت_ينكودير` | `libadvian.hashinghelpers.FrozendictEncoder` | دالة |
| `ليبادفيان_هاشينغيلبيرس_فروزينديكت_ينكودير_افتراضي` | `libadvian.hashinghelpers.FrozendictEncoder.default` | دالة |
| `ليبادفيان_هاشينغيلبيرس_فورجيفينج_ينكودير` | `libadvian.hashinghelpers.ForgivingEncoder` | دالة |
| `ليبادفيان_هاشينغيلبيرس_فورجيفينج_ينكودير_افتراضي` | `libadvian.hashinghelpers.ForgivingEncoder.default` | دالة |
| `ليبادفيان_هاشينغيلبيرس_يموبيليز` | `libadvian.hashinghelpers.immobilize` | دالة |
| `ليبادفيان_هاشينغيلبيرس_يموبيليز_خطأ` | `libadvian.hashinghelpers.ImmobilizeError` | دالة |
| `ليبادفيان_تسجيل_افتراضي_LOG_فورمات` | `libadvian.logging.DEFAULT_LOG_FORMAT` | ثابت |
| `ليبادفيان_تسجيل_كومون_افتراضي_LOG_فورمات` | `libadvian.logging.common.DEFAULT_LOG_FORMAT` | ثابت |
| `ليبادفيان_تيسثيلبيرس_عشوائي_PORT` | `libadvian.testhelpers.RANDOM_PORT` | ثابت |
| `ليبادفيان_هاشينغيلبيرس_فروزينديكت_DUMMY` | `libadvian.hashinghelpers.FROZENDICT_DUMMY` | ثابت |
