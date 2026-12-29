Last updated: 2026-12-04

# مكتبة chispa للغة APL

مكتبة chispa للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `chispa`.

## التثبيت

```
عمار مكتبة تحميل chispa
```

أو من داخل مشروعك:

```apl
استورد chispa
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `chispa`، فلازم تكون متسطبة:

```
pip install chispa
```

## الكلمات اللي بتضيفها

**73 عنصراً عربياً** (الدوال: 44، الثوابت: 29).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تشيسبا_افتراضي_فورماتس_افتراضي_فورماتس` | `chispa.default_formats.DefaultFormats` | دالة |
| `تشيسبا_بكولورس_بكولورس` | `chispa.bcolors.bcolors` | دالة |
| `تشيسبا_بكولورس_بلوي` | `chispa.bcolors.blue` | دالة |
| `تشيسبا_بكولورس_سطر_بلوي` | `chispa.bcolors.line_blue` | دالة |
| `تشيسبا_بكولورس_سطر_ريد` | `chispa.bcolors.line_red` | دالة |
| `تشيسبا_بكولورس_ونديرلين_نص` | `chispa.bcolors.underline_text` | دالة |
| `تشيسبا_تشيسبا` | `chispa.Chispa` | دالة |
| `تشيسبا_تشيسبا_اسيرت_دف_يكواليتي` | `chispa.Chispa.assert_df_equality` | دالة |
| `تشيسبا_داتافرام_كومبارير_ار_دفس_يكوال` | `chispa.dataframe_comparer.are_dfs_equal` | دالة |
| `تشيسبا_داتافرام_كومبارير_اسيرت_ابروكس_دف_يكواليتي` | `chispa.dataframe_comparer.assert_approx_df_equality` | دالة |
| `تشيسبا_داتافرام_كومبارير_اسيرت_دف_يكواليتي` | `chispa.dataframe_comparer.assert_df_equality` | دالة |
| `تشيسبا_داتافرام_كومبارير_بيانات_فراميس_نوت_يكوال_خطأ` | `chispa.dataframe_comparer.DataFramesNotEqualError` | دالة |
| `تشيسبا_رقم_هيلبيرس_نان_ساف_ابروكس_يكواليتي` | `chispa.number_helpers.nan_safe_approx_equality` | دالة |
| `تشيسبا_رقم_هيلبيرس_نان_ساف_يكواليتي` | `chispa.number_helpers.nan_safe_equality` | دالة |
| `تشيسبا_رقم_هيلبيرس_يسنان` | `chispa.number_helpers.isnan` | دالة |
| `تشيسبا_رو_كومبارير_ار_روس_ابروكس_يكوال` | `chispa.row_comparer.are_rows_approx_equal` | دالة |
| `تشيسبا_رو_كومبارير_ار_روس_يكوال` | `chispa.row_comparer.are_rows_equal` | دالة |
| `تشيسبا_رو_كومبارير_ار_روس_يكوال_ينهانسيد` | `chispa.row_comparer.are_rows_equal_enhanced` | دالة |
| `تشيسبا_روس_كومبارير_اسيرت_باسيك_روس_يكواليتي` | `chispa.rows_comparer.assert_basic_rows_equality` | دالة |
| `تشيسبا_روس_كومبارير_اسيرت_جينيريك_روس_يكواليتي` | `chispa.rows_comparer.assert_generic_rows_equality` | دالة |
| `تشيسبا_ستشيما_كومبارير_إنشاء_ستشيما_كومباريسون_تابل` | `chispa.schema_comparer.create_schema_comparison_table` | دالة |
| `تشيسبا_ستشيما_كومبارير_إنشاء_ستشيما_كومباريسون_تري` | `chispa.schema_comparer.create_schema_comparison_tree` | دالة |
| `تشيسبا_ستشيما_كومبارير_ار_داتاتيبيس_يكوال_يجنور_نولابل` | `chispa.schema_comparer.are_datatypes_equal_ignore_nullable` | دالة |
| `تشيسبا_ستشيما_كومبارير_ار_ستروكتفيلدس_يكوال` | `chispa.schema_comparer.are_structfields_equal` | دالة |
| `تشيسبا_ستشيما_كومبارير_ار_ستشيماس_يكوال_يجنور_نولابل` | `chispa.schema_comparer.are_schemas_equal_ignore_nullable` | دالة |
| `تشيسبا_ستشيما_كومبارير_اسيرت_باسيك_ستشيما_يكواليتي` | `chispa.schema_comparer.assert_basic_schema_equality` | دالة |
| `تشيسبا_ستشيما_كومبارير_اسيرت_ستشيما_يكواليتي` | `chispa.schema_comparer.assert_schema_equality` | دالة |
| `تشيسبا_ستشيما_كومبارير_اسيرت_ستشيما_يكواليتي_فول` | `chispa.schema_comparer.assert_schema_equality_full` | دالة |
| `تشيسبا_ستشيما_كومبارير_اسيرت_ستشيما_يكواليتي_يجنور_نولابل` | `chispa.schema_comparer.assert_schema_equality_ignore_nullable` | دالة |
| `تشيسبا_ستشيما_كومبارير_برينت_ستشيما_ديف` | `chispa.schema_comparer.print_schema_diff` | دالة |
| `تشيسبا_ستشيما_كومبارير_تشيك_يف_ستشيماس_ار_ويد` | `chispa.schema_comparer.check_if_schemas_are_wide` | دالة |
| `تشيسبا_ستشيما_كومبارير_ستشيماس_نوت_يكوال_خطأ` | `chispa.schema_comparer.SchemasNotEqualError` | دالة |
| `تشيسبا_ستشيما_كومبارير_هاندل_ستشيماس_نوت_يكوال` | `chispa.schema_comparer.handle_schemas_not_equal` | دالة |
| `تشيسبا_فورماتينج_فورماتس_ستيل` | `chispa.formatting.formats.Style` | دالة |
| `تشيسبا_فورماتينج_فورماتس_فورمات` | `chispa.formatting.formats.Format` | دالة |
| `تشيسبا_فورماتينج_فورماتس_فورمات_فروم_قائمة` | `chispa.formatting.formats.Format.from_list` | دالة |
| `تشيسبا_فورماتينج_فورماتس_فورمات_فروم_قاموس` | `chispa.formatting.formats.Format.from_dict` | دالة |
| `تشيسبا_فورماتينج_فورماتس_كولور` | `chispa.formatting.formats.Color` | دالة |
| `تشيسبا_فورماتينج_فورماتينج_إعداد_فورماتينج_إعداد` | `chispa.formatting.formatting_config.FormattingConfig` | دالة |
| `تشيسبا_كولومن_كومبارير_اسيرت_ابروكس_كولومن_يكواليتي` | `chispa.column_comparer.assert_approx_column_equality` | دالة |
| `تشيسبا_كولومن_كومبارير_اسيرت_كولومن_يكواليتي` | `chispa.column_comparer.assert_column_equality` | دالة |
| `تشيسبا_كولومن_كومبارير_كولومنس_نوت_يكوال_خطأ` | `chispa.column_comparer.ColumnsNotEqualError` | دالة |
| `تشيسبا_كومون_ينومس_اوتبوت_فورمات` | `chispa.common_enums.OutputFormat` | دالة |
| `تشيسبا_كومون_ينومس_نوع_اسم` | `chispa.common_enums.TypeName` | دالة |
| `تشيسبا_بكولورس_بكولورس_NC` | `chispa.bcolors.bcolors.NC` | ثابت |
| `تشيسبا_فورماتينج_RESET` | `chispa.formatting.RESET` | ثابت |
| `تشيسبا_فورماتينج_فورماتس_RESET` | `chispa.formatting.formats.RESET` | ثابت |
| `تشيسبا_فورماتينج_فورماتس_ستيل_BLINK` | `chispa.formatting.formats.Style.BLINK` | ثابت |
| `تشيسبا_فورماتينج_فورماتس_ستيل_BOLD` | `chispa.formatting.formats.Style.BOLD` | ثابت |
| `تشيسبا_فورماتينج_فورماتس_ستيل_HIDE` | `chispa.formatting.formats.Style.HIDE` | ثابت |
| `تشيسبا_فورماتينج_فورماتس_ستيل_ونديرلين` | `chispa.formatting.formats.Style.UNDERLINE` | ثابت |
| `تشيسبا_فورماتينج_فورماتس_ستيل_ينفيرت` | `chispa.formatting.formats.Style.INVERT` | ثابت |
| `تشيسبا_فورماتينج_فورماتس_كولور_BLACK` | `chispa.formatting.formats.Color.BLACK` | ثابت |
| `تشيسبا_فورماتينج_فورماتس_كولور_BLUE` | `chispa.formatting.formats.Color.BLUE` | ثابت |
| `تشيسبا_فورماتينج_فورماتس_كولور_CYAN` | `chispa.formatting.formats.Color.CYAN` | ثابت |
| `تشيسبا_فورماتينج_فورماتس_كولور_DARK_GRAY` | `chispa.formatting.formats.Color.DARK_GRAY` | ثابت |
| `تشيسبا_فورماتينج_فورماتس_كولور_GREEN` | `chispa.formatting.formats.Color.GREEN` | ثابت |
| `تشيسبا_فورماتينج_فورماتس_كولور_LIGHT_BLUE` | `chispa.formatting.formats.Color.LIGHT_BLUE` | ثابت |
| `تشيسبا_فورماتينج_فورماتس_كولور_LIGHT_CYAN` | `chispa.formatting.formats.Color.LIGHT_CYAN` | ثابت |
| `تشيسبا_فورماتينج_فورماتس_كولور_LIGHT_GRAY` | `chispa.formatting.formats.Color.LIGHT_GRAY` | ثابت |
| `تشيسبا_فورماتينج_فورماتس_كولور_LIGHT_GREEN` | `chispa.formatting.formats.Color.LIGHT_GREEN` | ثابت |
| `تشيسبا_فورماتينج_فورماتس_كولور_LIGHT_RED` | `chispa.formatting.formats.Color.LIGHT_RED` | ثابت |
| `تشيسبا_فورماتينج_فورماتس_كولور_LIGHT_بوربل` | `chispa.formatting.formats.Color.LIGHT_PURPLE` | ثابت |
| `تشيسبا_فورماتينج_فورماتس_كولور_LIGHT_يلو` | `chispa.formatting.formats.Color.LIGHT_YELLOW` | ثابت |
| `تشيسبا_فورماتينج_فورماتس_كولور_RED` | `chispa.formatting.formats.Color.RED` | ثابت |
| `تشيسبا_فورماتينج_فورماتس_كولور_WHITE` | `chispa.formatting.formats.Color.WHITE` | ثابت |
| `تشيسبا_فورماتينج_فورماتس_كولور_بوربل` | `chispa.formatting.formats.Color.PURPLE` | ثابت |
| `تشيسبا_فورماتينج_فورماتس_كولور_يلو` | `chispa.formatting.formats.Color.YELLOW` | ثابت |
| `تشيسبا_كومون_ينومس_اوتبوت_فورمات_TABLE` | `chispa.common_enums.OutputFormat.TABLE` | ثابت |
| `تشيسبا_كومون_ينومس_اوتبوت_فورمات_TREE` | `chispa.common_enums.OutputFormat.TREE` | ثابت |
| `تشيسبا_كومون_ينومس_نوع_اسم_ARRAY` | `chispa.common_enums.TypeName.ARRAY` | ثابت |
| `تشيسبا_كومون_ينومس_نوع_اسم_MAP` | `chispa.common_enums.TypeName.MAP` | ثابت |
| `تشيسبا_كومون_ينومس_نوع_اسم_ستروكت` | `chispa.common_enums.TypeName.STRUCT` | ثابت |
