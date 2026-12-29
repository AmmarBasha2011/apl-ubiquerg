Last updated: 2026-12-07

# مكتبة ubiquerg للغة APL

مكتبة ubiquerg للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ubiquerg`.

## التثبيت

```
عمار مكتبة تحميل ubiquerg
```

أو من داخل مشروعك:

```apl
استورد ubiquerg
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ubiquerg`، فلازم تكون متسطبة:

```
pip install ubiquerg
```

## الكلمات اللي بتضيفها

**67 عنصراً عربياً** (الدوال: 55، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وبيكويرج_باثس_بارس_ريجيستري_مسار` | `ubiquerg.paths.parse_registry_path` | دالة |
| `وبيكويرج_باثس_بارس_ريجيستري_مسار_صارم` | `ubiquerg.paths.parse_registry_path_strict` | دالة |
| `وبيكويرج_باثس_مكابس` | `ubiquerg.paths.mkabs` | دالة |
| `وبيكويرج_باثس_يكسباندباث` | `ubiquerg.paths.expandpath` | دالة |
| `وبيكويرج_سيستيم_هل_كوماند_كالابل` | `ubiquerg.system.is_command_callable` | دالة |
| `وبيكويرج_سيستيم_هل_وريتابل` | `ubiquerg.system.is_writable` | دالة |
| `وبيكويرج_فيليس_إنشاء_قفل` | `ubiquerg.files.create_lock` | دالة |
| `وبيكويرج_فيليس_إنشاء_ملف_راسيفري` | `ubiquerg.files.create_file_racefree` | دالة |
| `وبيكويرج_فيليس_احذف_قفل` | `ubiquerg.files.remove_lock` | دالة |
| `وبيكويرج_فيليس_انتظار_فور_قفل` | `ubiquerg.files.wait_for_lock` | دالة |
| `وبيكويرج_فيليس_تشيكسوم` | `ubiquerg.files.checksum` | دالة |
| `وبيكويرج_فيليس_حجم` | `ubiquerg.files.size` | دالة |
| `وبيكويرج_فيليس_حجم_ملف_إلى_نص` | `ubiquerg.files.filesize_to_str` | دالة |
| `وبيكويرج_فيليس_ماك_قفل_مسار` | `ubiquerg.files.make_lock_path` | دالة |
| `وبيكويرج_فيليس_ونتار` | `ubiquerg.files.untar` | دالة |
| `وبيكويرج_كلي_تولس_فيرسيون_ين_هيلب_بارسير` | `ubiquerg.cli_tools.VersionInHelpParser` | دالة |
| `وبيكويرج_كلي_تولس_فيرسيون_ين_هيلب_بارسير_ارج_ديفاولتس` | `ubiquerg.cli_tools.VersionInHelpParser.arg_defaults` | دالة |
| `وبيكويرج_كلي_تولس_فيرسيون_ين_هيلب_بارسير_توب_ليفيل_ارجس` | `ubiquerg.cli_tools.VersionInHelpParser.top_level_args` | دالة |
| `وبيكويرج_كلي_تولس_فيرسيون_ين_هيلب_بارسير_ديستس_حسب_سوبارسير` | `ubiquerg.cli_tools.VersionInHelpParser.dests_by_subparser` | دالة |
| `وبيكويرج_كلي_تولس_فيرسيون_ين_هيلب_بارسير_سوبارسيرس` | `ubiquerg.cli_tools.VersionInHelpParser.subparsers` | دالة |
| `وبيكويرج_كلي_تولس_فيرسيون_ين_هيلب_بارسير_سوبريس_ديفاولتس` | `ubiquerg.cli_tools.VersionInHelpParser.suppress_defaults` | دالة |
| `وبيكويرج_كلي_تولس_فيرسيون_ين_هيلب_بارسير_سوبكوماندس` | `ubiquerg.cli_tools.VersionInHelpParser.subcommands` | دالة |
| `وبيكويرج_كلي_تولس_فيرسيون_ين_هيلب_بارسير_فورمات_هيلب` | `ubiquerg.cli_tools.VersionInHelpParser.format_help` | دالة |
| `وبيكويرج_كلي_تولس_كونفيرت_قيمة` | `ubiquerg.cli_tools.convert_value` | دالة |
| `وبيكويرج_كلي_تولس_كويري_يس_نو` | `ubiquerg.cli_tools.query_yes_no` | دالة |
| `وبيكويرج_كوليكتيون_ديب_حدّث` | `ubiquerg.collection.deep_update` | دالة |
| `وبيكويرج_كوليكتيون_مجموعة_القوى` | `ubiquerg.collection.powerset` | دالة |
| `وبيكويرج_كوليكتيون_ميرج_ديكتس` | `ubiquerg.collection.merge_dicts` | دالة |
| `وبيكويرج_كوليكتيون_هل_كوليكتيون_ليك` | `ubiquerg.collection.is_collection_like` | دالة |
| `وبيكويرج_كوليكتيون_ونيقيفي` | `ubiquerg.collection.uniqify` | دالة |
| `وبيكويرج_ملف_لوكينج_اقرأ_قفل` | `ubiquerg.file_locking.read_lock` | دالة |
| `وبيكويرج_ملف_لوكينج_اكتب_قفل` | `ubiquerg.file_locking.write_lock` | دالة |
| `وبيكويرج_ملف_لوكينج_انتظار_فور_لوكس` | `ubiquerg.file_locking.wait_for_locks` | دالة |
| `وبيكويرج_ملف_لوكينج_ثري_لوكير` | `ubiquerg.file_locking.ThreeLocker` | دالة |
| `وبيكويرج_ملف_لوكينج_ثري_لوكير_إنشاء_اقرأ_قفل` | `ubiquerg.file_locking.ThreeLocker.create_read_lock` | دالة |
| `وبيكويرج_ملف_لوكينج_ثري_لوكير_إنشاء_اكتب_قفل` | `ubiquerg.file_locking.ThreeLocker.create_write_lock` | دالة |
| `وبيكويرج_ملف_لوكينج_ثري_لوكير_اقرأ_قفل` | `ubiquerg.file_locking.ThreeLocker.read_lock` | دالة |
| `وبيكويرج_ملف_لوكينج_ثري_لوكير_اقرأ_ونلوك` | `ubiquerg.file_locking.ThreeLocker.read_unlock` | دالة |
| `وبيكويرج_ملف_لوكينج_ثري_لوكير_اكتب_قفل` | `ubiquerg.file_locking.ThreeLocker.write_lock` | دالة |
| `وبيكويرج_ملف_لوكينج_ثري_لوكير_اكتب_ونلوك` | `ubiquerg.file_locking.ThreeLocker.write_unlock` | دالة |
| `وبيكويرج_ملف_لوكينج_ثري_لوكير_ضبط_ملف_مسار` | `ubiquerg.file_locking.ThreeLocker.set_file_path` | دالة |
| `وبيكويرج_ملف_لوكينج_لوكيد_اقرأ_ملف` | `ubiquerg.file_locking.locked_read_file` | دالة |
| `وبيكويرج_ملف_لوكينج_ماك_كل_قفل_باثس` | `ubiquerg.file_locking.make_all_lock_paths` | دالة |
| `وبيكويرج_ملف_لوكينج_واحد_لوكير` | `ubiquerg.file_locking.OneLocker` | دالة |
| `وبيكويرج_ملف_لوكينج_واحد_لوكير_اقرأ_قفل` | `ubiquerg.file_locking.OneLocker.read_lock` | دالة |
| `وبيكويرج_ملف_لوكينج_واحد_لوكير_اقرأ_ونلوك` | `ubiquerg.file_locking.OneLocker.read_unlock` | دالة |
| `وبيكويرج_ملف_لوكينج_واحد_لوكير_اكتب_قفل` | `ubiquerg.file_locking.OneLocker.write_lock` | دالة |
| `وبيكويرج_ملف_لوكينج_واحد_لوكير_اكتب_ونلوك` | `ubiquerg.file_locking.OneLocker.write_unlock` | دالة |
| `وبيكويرج_ملف_لوكينج_واحد_لوكير_ضبط_ملف_مسار` | `ubiquerg.file_locking.OneLocker.set_file_path` | دالة |
| `وبيكويرج_ملف_لوكينج_ينسور_اكتب_اكسيس` | `ubiquerg.file_locking.ensure_write_access` | دالة |
| `وبيكويرج_ملف_لوكينج_ينسور_لوكيد` | `ubiquerg.file_locking.ensure_locked` | دالة |
| `وبيكويرج_وقت_بارس_فرق_زمني` | `ubiquerg.time.parse_timedelta` | دالة |
| `وبيكويرج_ويب_هل_ورل` | `ubiquerg.web.is_url` | دالة |
| `وبيكويرج_ويب_يملك_ستشيم` | `ubiquerg.web.has_scheme` | دالة |
| `وبيكويرج_ينفيرونمينت_تمب_ينف` | `ubiquerg.environment.TmpEnv` | دالة |
| `وبيكويرج_READ` | `ubiquerg.READ` | ثابت |
| `وبيكويرج_WRITE` | `ubiquerg.WRITE` | ثابت |
| `وبيكويرج_فيليس_LOCK_بريفيكس` | `ubiquerg.files.LOCK_PREFIX` | ثابت |
| `وبيكويرج_كلي_تولس_سوبريس` | `ubiquerg.cli_tools.SUPPRESS` | ثابت |
| `وبيكويرج_ملف_لوكينج_LOCK_بريفيكس` | `ubiquerg.file_locking.LOCK_PREFIX` | ثابت |
| `وبيكويرج_ملف_لوكينج_PID` | `ubiquerg.file_locking.PID` | ثابت |
| `وبيكويرج_ملف_لوكينج_READ` | `ubiquerg.file_locking.READ` | ثابت |
| `وبيكويرج_ملف_لوكينج_READ_GLOB` | `ubiquerg.file_locking.READ_GLOB` | ثابت |
| `وبيكويرج_ملف_لوكينج_WRITE` | `ubiquerg.file_locking.WRITE` | ثابت |
| `وبيكويرج_ملف_لوكينج_سيجتيرم` | `ubiquerg.file_locking.SIGTERM` | ثابت |
| `وبيكويرج_ملف_لوكينج_سيجينت` | `ubiquerg.file_locking.SIGINT` | ثابت |
| `وبيكويرج_ملف_لوكينج_ونيفيرسال` | `ubiquerg.file_locking.UNIVERSAL` | ثابت |
