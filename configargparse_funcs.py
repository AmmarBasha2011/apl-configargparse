"""مولّد تلقائياً — مكتبة configargparse لـ APL.

مكتبة configargparse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية configargparse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONFIGARGPARSE_FUNCS = {
    "كونفيجارجبارس_YAML_إعداد_ملف_بارسير": "configargparse.YAMLConfigFileParser",
    "كونفيجارجبارس_YAML_إعداد_ملف_بارسير_بارس": "configargparse.YAMLConfigFileParser.parse",
    "كونفيجارجبارس_YAML_إعداد_ملف_بارسير_جلب_سينتاكس_ديسكريبتيون": "configargparse.YAMLConfigFileParser.get_syntax_description",
    "كونفيجارجبارس_YAML_إعداد_ملف_بارسير_سيرياليز": "configargparse.YAMLConfigFileParser.serialize",
    "كونفيجارجبارس_أضف_ارجومينت": "configargparse.add_argument",
    "كونفيجارجبارس_إعداد_ملف_بارسير": "configargparse.ConfigFileParser",
    "كونفيجارجبارس_إعداد_ملف_بارسير_استثناء": "configargparse.ConfigFileParserException",
    "كونفيجارجبارس_إعداد_ملف_بارسير_بارس": "configargparse.ConfigFileParser.parse",
    "كونفيجارجبارس_إعداد_ملف_بارسير_جلب_سينتاكس_ديسكريبتيون": "configargparse.ConfigFileParser.get_syntax_description",
    "كونفيجارجبارس_إعداد_ملف_بارسير_سيرياليز": "configargparse.ConfigFileParser.serialize",
    "كونفيجارجبارس_إعداد_ملف_بارسير_ميسينج_ديبيندينسي": "configargparse.ConfigFileParserMissingDependency",
    "كونفيجارجبارس_ارجومينت_بارسير": "configargparse.ArgumentParser",
    "كونفيجارجبارس_ارجومينت_بارسير_اكتب_إعداد_ملف": "configargparse.ArgumentParser.write_config_file",
    "كونفيجارجبارس_ارجومينت_بارسير_بارس": "configargparse.ArgumentParser.parse",
    "كونفيجارجبارس_ارجومينت_بارسير_بارس_ارجس": "configargparse.ArgumentParser.parse_args",
    "كونفيجارجبارس_ارجومينت_بارسير_بارس_كنون": "configargparse.ArgumentParser.parse_known",
    "كونفيجارجبارس_ارجومينت_بارسير_بارس_كنون_ارجس": "configargparse.ArgumentParser.parse_known_args",
    "كونفيجارجبارس_ارجومينت_بارسير_بارس_كنون_ينتيرميكسيد_ارجس": "configargparse.ArgumentParser.parse_known_intermixed_args",
    "كونفيجارجبارس_ارجومينت_بارسير_بارس_ينتيرميكسيد_ارجس": "configargparse.ArgumentParser.parse_intermixed_args",
    "كونفيجارجبارس_ارجومينت_بارسير_برينت_قيم": "configargparse.ArgumentParser.print_values",
    "كونفيجارجبارس_ارجومينت_بارسير_جلب_بوسيبل_إعداد_مفاتيح": "configargparse.ArgumentParser.get_possible_config_keys",
    "كونفيجارجبارس_ارجومينت_بارسير_جلب_ساورك_إلى_سيتينجس_قاموس": "configargparse.ArgumentParser.get_source_to_settings_dict",
    "كونفيجارجبارس_ارجومينت_بارسير_جلب_عناصر_فور_إعداد_ملف_اوتبوت": "configargparse.ArgumentParser.get_items_for_config_file_output",
    "كونفيجارجبارس_ارجومينت_بارسير_جلب_كوماند_سطر_مفتاح_فور_ونكنون_إعداد_ملف_سيتينج": "configargparse.ArgumentParser.get_command_line_key_for_unknown_config_file_setting",
    "كونفيجارجبارس_ارجومينت_بارسير_فورمات_قيم": "configargparse.ArgumentParser.format_values",
    "كونفيجارجبارس_ارجومينت_بارسير_فورمات_هيلب": "configargparse.ArgumentParser.format_help",
    "كونفيجارجبارس_ارجومينت_بارسير_كونفيرت_عنصر_إلى_كوماند_سطر_ارج": "configargparse.ArgumentParser.convert_item_to_command_line_arg",
    "كونفيجارجبارس_ارجومينت_ديفاولتس_راو_هيلب_فورماتير": "configargparse.ArgumentDefaultsRawHelpFormatter",
    "كونفيجارجبارس_افتراضي_إعداد_ملف_بارسير": "configargparse.DefaultConfigFileParser",
    "كونفيجارجبارس_افتراضي_إعداد_ملف_بارسير_بارس": "configargparse.DefaultConfigFileParser.parse",
    "كونفيجارجبارس_افتراضي_إعداد_ملف_بارسير_جلب_سينتاكس_ديسكريبتيون": "configargparse.DefaultConfigFileParser.get_syntax_description",
    "كونفيجارجبارس_افتراضي_إعداد_ملف_بارسير_سيرياليز": "configargparse.DefaultConfigFileParser.serialize",
    "كونفيجارجبارس_الريدي_عند_كوماند_سطر": "configargparse.already_on_command_line",
    "كونفيجارجبارس_بارس_تومل_سيكتيون_اسم": "configargparse.parse_toml_section_name",
    "كونفيجارجبارس_تومل_إعداد_بارسير": "configargparse.TomlConfigParser",
    "كونفيجارجبارس_تومل_إعداد_بارسير_بارس": "configargparse.TomlConfigParser.parse",
    "كونفيجارجبارس_تومل_إعداد_بارسير_جلب_سينتاكس_ديسكريبتيون": "configargparse.TomlConfigParser.get_syntax_description",
    "كونفيجارجبارس_تومل_إعداد_بارسير_سيرياليز": "configargparse.TomlConfigParser.serialize",
    "كونفيجارجبارس_جلب_ارجومينت_بارسير": "configargparse.get_argument_parser",
    "كونفيجارجبارس_جلب_تومل_سيكتيون": "configargparse.get_toml_section",
    "كونفيجارجبارس_كومبوسيت_إعداد_بارسير": "configargparse.CompositeConfigParser",
    "كونفيجارجبارس_كومبوسيت_إعداد_بارسير_بارس": "configargparse.CompositeConfigParser.parse",
    "كونفيجارجبارس_كومبوسيت_إعداد_بارسير_جلب_سينتاكس_ديسكريبتيون": "configargparse.CompositeConfigParser.get_syntax_description",
    "كونفيجارجبارس_كومبوسيت_إعداد_بارسير_سيرياليز": "configargparse.CompositeConfigParser.serialize",
    "كونفيجارجبارس_كونفيجبارسير_إعداد_ملف_بارسير": "configargparse.ConfigparserConfigFileParser",
    "كونفيجارجبارس_كونفيجبارسير_إعداد_ملف_بارسير_بارس": "configargparse.ConfigparserConfigFileParser.parse",
    "كونفيجارجبارس_كونفيجبارسير_إعداد_ملف_بارسير_جلب_سينتاكس_ديسكريبتيون": "configargparse.ConfigparserConfigFileParser.get_syntax_description",
    "كونفيجارجبارس_كونفيجبارسير_إعداد_ملف_بارسير_سيرياليز": "configargparse.ConfigparserConfigFileParser.serialize",
    "كونفيجارجبارس_ونكوت_نص": "configargparse.unquote_str",
    "كونفيجارجبارس_يني_إعداد_بارسير": "configargparse.IniConfigParser",
    "كونفيجارجبارس_يني_إعداد_بارسير_بارس": "configargparse.IniConfigParser.parse",
    "كونفيجارجبارس_يني_إعداد_بارسير_جلب_سينتاكس_ديسكريبتيون": "configargparse.IniConfigParser.get_syntax_description",
    "كونفيجارجبارس_يني_إعداد_بارسير_سيرياليز": "configargparse.IniConfigParser.serialize",
    "كونفيجارجبارس_ينيت_ارجومينت_بارسير": "configargparse.init_argument_parser",
}

CONFIGARGPARSE_CONSTS = {
    "كونفيجارجبارس_ONE_OR_MORE": "configargparse.ONE_OR_MORE",
    "كونفيجارجبارس_ZERO_OR_MORE": "configargparse.ZERO_OR_MORE",
    "كونفيجارجبارس_بارسير": "configargparse.PARSER",
    "كونفيجارجبارس_ريميندير": "configargparse.REMAINDER",
    "كونفيجارجبارس_سوبريس": "configargparse.SUPPRESS",
    "كونفيجارجبارس_وبتيونال": "configargparse.OPTIONAL",
}

IMPORT_MODULES = ['configargparse']
IMPORT_CHECK = r"(?<![\w.])(?:configargparse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONFIGARGPARSE_HELP = [
    "# configargparse - مكتبة configargparse للغة APL",
]

_CONFIGARGPARSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _configargparse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONFIGARGPARSE_CONSTS:
        return CONFIGARGPARSE_CONSTS[word]
    if word in CONFIGARGPARSE_FUNCS:
        return CONFIGARGPARSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONFIGARGPARSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONFIGARGPARSE_TOKEN.sub(_configargparse_replace, text)
