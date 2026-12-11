"""مولّد تلقائياً — مكتبة infrabot لـ APL.

مكتبة infrabot للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية infrabot، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INFRABOT_FUNCS = {
    "ينفرابوت_ابي_بدء_تشات_سيسيون": "infrabot.api.start_chat_session",
    "ينفرابوت_ابي_ينيت_بروجيكت": "infrabot.api.init_project",
    "ينفرابوت_كلي_إنشاء_كومبونينت": "infrabot.cli.create_component",
    "ينفرابوت_كلي_احذف_كومبونينت": "infrabot.cli.delete_component",
    "ينفرابوت_كلي_ديستروي_كومبونينت": "infrabot.cli.destroy_component",
    "ينفرابوت_كلي_فيرسيون": "infrabot.cli.version",
    "ينفرابوت_كلي_ينيت_بروجيكت": "infrabot.cli.init_project",
    "ينفرابوت_وتيلس_بارسينج_يكستراكت_كود_بلوكس": "infrabot.utils.parsing.extract_code_blocks",
    "ينفرابوت_وتيلس_تسجيل_إعداد_سيتوب_تسجيل": "infrabot.utils.logging_config.setup_logging",
    "ينفرابوت_وتيلس_ملف_ذاكرة_مؤقتة_ريكورسيف_هاش": "infrabot.utils.file_cache.recursive_hash",
    "ينفرابوت_وتيلس_ملف_ذاكرة_مؤقتة_ملف_ذاكرة_مؤقتة": "infrabot.utils.file_cache.file_cache",
    "ينفرابوت_وتيلس_ملف_ذاكرة_مؤقتة_هاش_كود": "infrabot.utils.file_cache.hash_code",
    "ينفرابوت_وتيلس_وس_انسخ_اسيتس": "infrabot.utils.os.copy_assets",
    "ينفرابوت_وتيلس_وس_جلب_باكاج_ديريكتوري": "infrabot.utils.os.get_package_directory",
    "ينفرابوت_ي_إعداد_جلب_وبيني_كلينت": "infrabot.ai.config.get_openai_client",
    "ينفرابوت_ي_تشات_تشات_سيسيون": "infrabot.ai.chat.ChatSession",
    "ينفرابوت_ي_تشات_تشات_سيسيون_بدء_تشات": "infrabot.ai.chat.ChatSession.start_chat",
    "ينفرابوت_ي_تيرافورم_جينيراتور_جين_تيرافورم": "infrabot.ai.terraform_generator.gen_terraform",
    "ينفرابوت_ي_تيرافورم_جينيراتور_سجل_تيرافورم_خطأ": "infrabot.ai.terraform_generator.log_terraform_error",
    "ينفرابوت_ي_تيرافورم_جينيراتور_فيكس_تيرافورم": "infrabot.ai.terraform_generator.fix_terraform",
    "ينفرابوت_ي_سوماري_سوماريز_تيرافورم_بلان": "infrabot.ai.summary.summarize_terraform_plan",
    "ينفرابوت_ينفرا_وتيلس_تيرافورم_تيرافورم_غلاف": "infrabot.infra_utils.terraform.TerraformWrapper",
    "ينفرابوت_ينفرا_وتيلس_تيرافورم_تيرافورم_غلاف_ابلي": "infrabot.infra_utils.terraform.TerraformWrapper.apply",
    "ينفرابوت_ينفرا_وتيلس_تيرافورم_تيرافورم_غلاف_بلان": "infrabot.infra_utils.terraform.TerraformWrapper.plan",
    "ينفرابوت_ينفرا_وتيلس_تيرافورم_تيرافورم_غلاف_حمّل_مين_تف_ملف": "infrabot.infra_utils.terraform.TerraformWrapper.load_main_tf_file",
    "ينفرابوت_ينفرا_وتيلس_تيرافورم_تيرافورم_غلاف_ديستروي": "infrabot.infra_utils.terraform.TerraformWrapper.destroy",
    "ينفرابوت_ينفرا_وتيلس_تيرافورم_تيرافورم_غلاف_ساف_مين_تف_ملف": "infrabot.infra_utils.terraform.TerraformWrapper.save_main_tf_file",
    "ينفرابوت_ينفرا_وتيلس_تيرافورم_تيرافورم_غلاف_شغّل_كوماند": "infrabot.infra_utils.terraform.TerraformWrapper.run_command",
    "ينفرابوت_ينفرا_وتيلس_تيرافورم_تيرافورم_غلاف_ينيت": "infrabot.infra_utils.terraform.TerraformWrapper.init",
    "ينفرابوت_ينفرا_وتيلس_كومبونينت_ماناجير_تيرافورم_كومبونينت": "infrabot.infra_utils.component_manager.TerraformComponent",
    "ينفرابوت_ينفرا_وتيلس_كومبونينت_ماناجير_تيرافورم_كومبونينت_فروم_وركدير": "infrabot.infra_utils.component_manager.TerraformComponent.from_workdir",
    "ينفرابوت_ينفرا_وتيلس_كومبونينت_ماناجير_تيرافورم_كومبونينت_ماناجير": "infrabot.infra_utils.component_manager.TerraformComponentManager",
    "ينفرابوت_ينفرا_وتيلس_كومبونينت_ماناجير_تيرافورم_كومبونينت_ماناجير_ساف_كومبونينت": "infrabot.infra_utils.component_manager.TerraformComponentManager.save_component",
    "ينفرابوت_ينفرا_وتيلس_كومبونينت_ماناجير_تيرافورم_كومبونينت_ماناجير_قائمة_كومبونينتس": "infrabot.infra_utils.component_manager.TerraformComponentManager.list_components",
    "ينفرابوت_ينفرا_وتيلس_كومبونينت_ماناجير_تيرافورم_كومبونينت_ماناجير_كلينوب_كومبونينت": "infrabot.infra_utils.component_manager.TerraformComponentManager.cleanup_component",
    "ينفرابوت_ينفرا_وتيلس_كومبونينت_ماناجير_تيرافورم_كومبونينت_ماناجير_كومبونينت_يكسيستس": "infrabot.infra_utils.component_manager.TerraformComponentManager.component_exists",
    "ينفرابوت_ينفرا_وتيلس_كومبونينت_ماناجير_تيرافورم_كومبونينت_ماناجير_ينسور_بروجيكت_ينيتياليزيد": "infrabot.infra_utils.component_manager.TerraformComponentManager.ensure_project_initialized",
}

INFRABOT_CONSTS = {
    "ينفرابوت_كلي_وركدير": "infrabot.cli.WORKDIR",
    "ينفرابوت_وتيلس_ملف_ذاكرة_مؤقتة_MAX_DEPTH": "infrabot.utils.file_cache.MAX_DEPTH",
    "ينفرابوت_ي_إعداد_تيرافورم_FIX_سيستيم_برومبت": "infrabot.ai.config.TERRAFORM_FIX_SYSTEM_PROMPT",
    "ينفرابوت_ي_إعداد_تيرافورم_سيستيم_برومبت": "infrabot.ai.config.TERRAFORM_SYSTEM_PROMPT",
    "ينفرابوت_ي_إعداد_لانجفوس_ينابليد": "infrabot.ai.config.LANGFUSE_ENABLED",
    "ينفرابوت_ي_تيرافورم_جينيراتور_تيرافورم_FIX_سيستيم_برومبت": "infrabot.ai.terraform_generator.TERRAFORM_FIX_SYSTEM_PROMPT",
    "ينفرابوت_ي_تيرافورم_جينيراتور_تيرافورم_سيستيم_برومبت": "infrabot.ai.terraform_generator.TERRAFORM_SYSTEM_PROMPT",
    "ينفرابوت_ي_تيرافورم_جينيراتور_لانجفوس_ينابليد": "infrabot.ai.terraform_generator.LANGFUSE_ENABLED",
}

IMPORT_MODULES = ['infrabot', 'infrabot.ai.chat', 'infrabot.ai.config', 'infrabot.ai.summary', 'infrabot.ai.terraform_generator', 'infrabot.api', 'infrabot.cli', 'infrabot.infra_utils.component_manager', 'infrabot.infra_utils.terraform', 'infrabot.utils.file_cache', 'infrabot.utils.logging_config', 'infrabot.utils.os', 'infrabot.utils.parsing']
IMPORT_CHECK = r"(?<![\w.])(?:infrabot)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INFRABOT_HELP = [
    "# infrabot - مكتبة infrabot للغة APL",
]

_INFRABOT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _infrabot_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INFRABOT_CONSTS:
        return INFRABOT_CONSTS[word]
    if word in INFRABOT_FUNCS:
        return INFRABOT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INFRABOT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INFRABOT_TOKEN.sub(_infrabot_replace, text)
