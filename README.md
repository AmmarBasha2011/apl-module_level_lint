Last updated: 2026-12-05

# مكتبة module_level_lint للغة APL

مكتبة module_level_lint للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `module_level_lint`.

## التثبيت

```
عمار مكتبة تحميل module_level_lint
```

أو من داخل مشروعك:

```apl
استورد module_level_lint
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `module_level_lint`، فلازم تكون متسطبة:

```
pip install module-level-lint
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 16، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مودول_ليفيل_لينت_بلوجين` | `module_level_lint.Plugin` | دالة |
| `مودول_ليفيل_لينت_بلوجين_أضف_خيارات` | `module_level_lint.Plugin.add_options` | دالة |
| `مودول_ليفيل_لينت_بلوجين_بارس_خيارات` | `module_level_lint.Plugin.parse_options` | دالة |
| `مودول_ليفيل_لينت_بلوجين_شغّل` | `module_level_lint.Plugin.run` | دالة |
| `مودول_ليفيل_لينت_خطأ_خطأ` | `module_level_lint.error.Error` | دالة |
| `مودول_ليفيل_لينت_فورمات_تريم_أسطر` | `module_level_lint.format.trim_lines` | دالة |
| `مودول_ليفيل_لينت_فورمات_كسول_فورمات` | `module_level_lint.format.lazy_format` | دالة |
| `مودول_ليفيل_لينت_فورمات_كسول_فيسيتور` | `module_level_lint.format.LazyVisitor` | دالة |
| `مودول_ليفيل_لينت_فورمات_كسول_فيسيتور_فيسيت_مودول` | `module_level_lint.format.LazyVisitor.visit_Module` | دالة |
| `مودول_ليفيل_لينت_لينت_فيسيتور` | `module_level_lint.lint.Visitor` | دالة |
| `مودول_ليفيل_لينت_لينت_فيسيتور_تشيك` | `module_level_lint.lint.Visitor.check` | دالة |
| `مودول_ليفيل_لينت_لينت_فيسيتور_فيسيت_مودول` | `module_level_lint.lint.Visitor.visit_Module` | دالة |
| `مودول_ليفيل_لينت_لينت_نود_نوع` | `module_level_lint.lint.NodeType` | دالة |
| `مودول_ليفيل_لينت_وتيلس_هل_دوندير` | `module_level_lint.utils.is_dunder` | دالة |
| `مودول_ليفيل_لينت_وتيلس_هل_فوتور_يمبورت` | `module_level_lint.utils.is_future_import` | دالة |
| `مودول_ليفيل_لينت_وتيلس_هل_مودول_دوكسترينج` | `module_level_lint.utils.is_module_docstring` | دالة |
| `مودول_ليفيل_لينت_خطأ_خطأ_مل01` | `module_level_lint.error.Error.MLL001` | ثابت |
| `مودول_ليفيل_لينت_خطأ_خطأ_مل02` | `module_level_lint.error.Error.MLL002` | ثابت |
| `مودول_ليفيل_لينت_خطأ_خطأ_مل03` | `module_level_lint.error.Error.MLL003` | ثابت |
| `مودول_ليفيل_لينت_خطأ_خطأ_مل04` | `module_level_lint.error.Error.MLL004` | ثابت |
| `مودول_ليفيل_لينت_لينت_نود_نوع_OTHER_CODE` | `module_level_lint.lint.NodeType.OTHER_CODE` | ثابت |
| `مودول_ليفيل_لينت_لينت_نود_نوع_فوتور_يمبورت` | `module_level_lint.lint.NodeType.FUTURE_IMPORT` | ثابت |
| `مودول_ليفيل_لينت_لينت_نود_نوع_مودول_دوكسترينج` | `module_level_lint.lint.NodeType.MODULE_DOCSTRING` | ثابت |
| `مودول_ليفيل_لينت_لينت_نود_نوع_مودول_دوندير` | `module_level_lint.lint.NodeType.MODULE_DUNDER` | ثابت |
| `مودول_ليفيل_لينت_لينت_نود_نوع_ونينيتياليزيد` | `module_level_lint.lint.NodeType.UNINITIALIZED` | ثابت |
| `مودول_ليفيل_لينت_وتيلس_دوندير_باتيرن` | `module_level_lint.utils.DUNDER_PATTERN` | ثابت |
