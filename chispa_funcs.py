"""مولّد تلقائياً — مكتبة chispa لـ APL.

مكتبة chispa للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية chispa، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHISPA_FUNCS = {
    "تشيسبا_افتراضي_فورماتس_افتراضي_فورماتس": "chispa.default_formats.DefaultFormats",
    "تشيسبا_بكولورس_بكولورس": "chispa.bcolors.bcolors",
    "تشيسبا_بكولورس_بلوي": "chispa.bcolors.blue",
    "تشيسبا_بكولورس_سطر_بلوي": "chispa.bcolors.line_blue",
    "تشيسبا_بكولورس_سطر_ريد": "chispa.bcolors.line_red",
    "تشيسبا_بكولورس_ونديرلين_نص": "chispa.bcolors.underline_text",
    "تشيسبا_تشيسبا": "chispa.Chispa",
    "تشيسبا_تشيسبا_اسيرت_دف_يكواليتي": "chispa.Chispa.assert_df_equality",
    "تشيسبا_داتافرام_كومبارير_ار_دفس_يكوال": "chispa.dataframe_comparer.are_dfs_equal",
    "تشيسبا_داتافرام_كومبارير_اسيرت_ابروكس_دف_يكواليتي": "chispa.dataframe_comparer.assert_approx_df_equality",
    "تشيسبا_داتافرام_كومبارير_اسيرت_دف_يكواليتي": "chispa.dataframe_comparer.assert_df_equality",
    "تشيسبا_داتافرام_كومبارير_بيانات_فراميس_نوت_يكوال_خطأ": "chispa.dataframe_comparer.DataFramesNotEqualError",
    "تشيسبا_رقم_هيلبيرس_نان_ساف_ابروكس_يكواليتي": "chispa.number_helpers.nan_safe_approx_equality",
    "تشيسبا_رقم_هيلبيرس_نان_ساف_يكواليتي": "chispa.number_helpers.nan_safe_equality",
    "تشيسبا_رقم_هيلبيرس_يسنان": "chispa.number_helpers.isnan",
    "تشيسبا_رو_كومبارير_ار_روس_ابروكس_يكوال": "chispa.row_comparer.are_rows_approx_equal",
    "تشيسبا_رو_كومبارير_ار_روس_يكوال": "chispa.row_comparer.are_rows_equal",
    "تشيسبا_رو_كومبارير_ار_روس_يكوال_ينهانسيد": "chispa.row_comparer.are_rows_equal_enhanced",
    "تشيسبا_روس_كومبارير_اسيرت_باسيك_روس_يكواليتي": "chispa.rows_comparer.assert_basic_rows_equality",
    "تشيسبا_روس_كومبارير_اسيرت_جينيريك_روس_يكواليتي": "chispa.rows_comparer.assert_generic_rows_equality",
    "تشيسبا_ستشيما_كومبارير_إنشاء_ستشيما_كومباريسون_تابل": "chispa.schema_comparer.create_schema_comparison_table",
    "تشيسبا_ستشيما_كومبارير_إنشاء_ستشيما_كومباريسون_تري": "chispa.schema_comparer.create_schema_comparison_tree",
    "تشيسبا_ستشيما_كومبارير_ار_داتاتيبيس_يكوال_يجنور_نولابل": "chispa.schema_comparer.are_datatypes_equal_ignore_nullable",
    "تشيسبا_ستشيما_كومبارير_ار_ستروكتفيلدس_يكوال": "chispa.schema_comparer.are_structfields_equal",
    "تشيسبا_ستشيما_كومبارير_ار_ستشيماس_يكوال_يجنور_نولابل": "chispa.schema_comparer.are_schemas_equal_ignore_nullable",
    "تشيسبا_ستشيما_كومبارير_اسيرت_باسيك_ستشيما_يكواليتي": "chispa.schema_comparer.assert_basic_schema_equality",
    "تشيسبا_ستشيما_كومبارير_اسيرت_ستشيما_يكواليتي": "chispa.schema_comparer.assert_schema_equality",
    "تشيسبا_ستشيما_كومبارير_اسيرت_ستشيما_يكواليتي_فول": "chispa.schema_comparer.assert_schema_equality_full",
    "تشيسبا_ستشيما_كومبارير_اسيرت_ستشيما_يكواليتي_يجنور_نولابل": "chispa.schema_comparer.assert_schema_equality_ignore_nullable",
    "تشيسبا_ستشيما_كومبارير_برينت_ستشيما_ديف": "chispa.schema_comparer.print_schema_diff",
    "تشيسبا_ستشيما_كومبارير_تشيك_يف_ستشيماس_ار_ويد": "chispa.schema_comparer.check_if_schemas_are_wide",
    "تشيسبا_ستشيما_كومبارير_ستشيماس_نوت_يكوال_خطأ": "chispa.schema_comparer.SchemasNotEqualError",
    "تشيسبا_ستشيما_كومبارير_هاندل_ستشيماس_نوت_يكوال": "chispa.schema_comparer.handle_schemas_not_equal",
    "تشيسبا_فورماتينج_فورماتس_ستيل": "chispa.formatting.formats.Style",
    "تشيسبا_فورماتينج_فورماتس_فورمات": "chispa.formatting.formats.Format",
    "تشيسبا_فورماتينج_فورماتس_فورمات_فروم_قائمة": "chispa.formatting.formats.Format.from_list",
    "تشيسبا_فورماتينج_فورماتس_فورمات_فروم_قاموس": "chispa.formatting.formats.Format.from_dict",
    "تشيسبا_فورماتينج_فورماتس_كولور": "chispa.formatting.formats.Color",
    "تشيسبا_فورماتينج_فورماتينج_إعداد_فورماتينج_إعداد": "chispa.formatting.formatting_config.FormattingConfig",
    "تشيسبا_كولومن_كومبارير_اسيرت_ابروكس_كولومن_يكواليتي": "chispa.column_comparer.assert_approx_column_equality",
    "تشيسبا_كولومن_كومبارير_اسيرت_كولومن_يكواليتي": "chispa.column_comparer.assert_column_equality",
    "تشيسبا_كولومن_كومبارير_كولومنس_نوت_يكوال_خطأ": "chispa.column_comparer.ColumnsNotEqualError",
    "تشيسبا_كومون_ينومس_اوتبوت_فورمات": "chispa.common_enums.OutputFormat",
    "تشيسبا_كومون_ينومس_نوع_اسم": "chispa.common_enums.TypeName",
}

CHISPA_CONSTS = {
    "تشيسبا_بكولورس_بكولورس_NC": "chispa.bcolors.bcolors.NC",
    "تشيسبا_فورماتينج_RESET": "chispa.formatting.RESET",
    "تشيسبا_فورماتينج_فورماتس_RESET": "chispa.formatting.formats.RESET",
    "تشيسبا_فورماتينج_فورماتس_ستيل_BLINK": "chispa.formatting.formats.Style.BLINK",
    "تشيسبا_فورماتينج_فورماتس_ستيل_BOLD": "chispa.formatting.formats.Style.BOLD",
    "تشيسبا_فورماتينج_فورماتس_ستيل_HIDE": "chispa.formatting.formats.Style.HIDE",
    "تشيسبا_فورماتينج_فورماتس_ستيل_ونديرلين": "chispa.formatting.formats.Style.UNDERLINE",
    "تشيسبا_فورماتينج_فورماتس_ستيل_ينفيرت": "chispa.formatting.formats.Style.INVERT",
    "تشيسبا_فورماتينج_فورماتس_كولور_BLACK": "chispa.formatting.formats.Color.BLACK",
    "تشيسبا_فورماتينج_فورماتس_كولور_BLUE": "chispa.formatting.formats.Color.BLUE",
    "تشيسبا_فورماتينج_فورماتس_كولور_CYAN": "chispa.formatting.formats.Color.CYAN",
    "تشيسبا_فورماتينج_فورماتس_كولور_DARK_GRAY": "chispa.formatting.formats.Color.DARK_GRAY",
    "تشيسبا_فورماتينج_فورماتس_كولور_GREEN": "chispa.formatting.formats.Color.GREEN",
    "تشيسبا_فورماتينج_فورماتس_كولور_LIGHT_BLUE": "chispa.formatting.formats.Color.LIGHT_BLUE",
    "تشيسبا_فورماتينج_فورماتس_كولور_LIGHT_CYAN": "chispa.formatting.formats.Color.LIGHT_CYAN",
    "تشيسبا_فورماتينج_فورماتس_كولور_LIGHT_GRAY": "chispa.formatting.formats.Color.LIGHT_GRAY",
    "تشيسبا_فورماتينج_فورماتس_كولور_LIGHT_GREEN": "chispa.formatting.formats.Color.LIGHT_GREEN",
    "تشيسبا_فورماتينج_فورماتس_كولور_LIGHT_RED": "chispa.formatting.formats.Color.LIGHT_RED",
    "تشيسبا_فورماتينج_فورماتس_كولور_LIGHT_بوربل": "chispa.formatting.formats.Color.LIGHT_PURPLE",
    "تشيسبا_فورماتينج_فورماتس_كولور_LIGHT_يلو": "chispa.formatting.formats.Color.LIGHT_YELLOW",
    "تشيسبا_فورماتينج_فورماتس_كولور_RED": "chispa.formatting.formats.Color.RED",
    "تشيسبا_فورماتينج_فورماتس_كولور_WHITE": "chispa.formatting.formats.Color.WHITE",
    "تشيسبا_فورماتينج_فورماتس_كولور_بوربل": "chispa.formatting.formats.Color.PURPLE",
    "تشيسبا_فورماتينج_فورماتس_كولور_يلو": "chispa.formatting.formats.Color.YELLOW",
    "تشيسبا_كومون_ينومس_اوتبوت_فورمات_TABLE": "chispa.common_enums.OutputFormat.TABLE",
    "تشيسبا_كومون_ينومس_اوتبوت_فورمات_TREE": "chispa.common_enums.OutputFormat.TREE",
    "تشيسبا_كومون_ينومس_نوع_اسم_ARRAY": "chispa.common_enums.TypeName.ARRAY",
    "تشيسبا_كومون_ينومس_نوع_اسم_MAP": "chispa.common_enums.TypeName.MAP",
    "تشيسبا_كومون_ينومس_نوع_اسم_ستروكت": "chispa.common_enums.TypeName.STRUCT",
}

IMPORT_MODULES = ['chispa', 'chispa.bcolors', 'chispa.column_comparer', 'chispa.common_enums', 'chispa.dataframe_comparer', 'chispa.default_formats', 'chispa.formatting', 'chispa.formatting.format_string', 'chispa.formatting.formats', 'chispa.formatting.formatting_config', 'chispa.number_helpers', 'chispa.row_comparer', 'chispa.rows_comparer', 'chispa.schema_comparer']
IMPORT_CHECK = r"(?<![\w.])(?:chispa)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHISPA_HELP = [
    "# chispa - مكتبة chispa للغة APL",
]

_CHISPA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _chispa_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHISPA_CONSTS:
        return CHISPA_CONSTS[word]
    if word in CHISPA_FUNCS:
        return CHISPA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHISPA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHISPA_TOKEN.sub(_chispa_replace, text)
