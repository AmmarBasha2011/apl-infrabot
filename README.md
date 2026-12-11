# مكتبة infrabot للغة APL

مكتبة infrabot للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `infrabot`.

## التثبيت

```
عمار مكتبة تحميل infrabot
```

أو من داخل مشروعك:

```apl
استورد infrabot
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `infrabot`، فلازم تكون متسطبة:

```
pip install infrabot
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 37، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ينفرابوت_ابي_بدء_تشات_سيسيون` | `infrabot.api.start_chat_session` | دالة |
| `ينفرابوت_ابي_ينيت_بروجيكت` | `infrabot.api.init_project` | دالة |
| `ينفرابوت_كلي_إنشاء_كومبونينت` | `infrabot.cli.create_component` | دالة |
| `ينفرابوت_كلي_احذف_كومبونينت` | `infrabot.cli.delete_component` | دالة |
| `ينفرابوت_كلي_ديستروي_كومبونينت` | `infrabot.cli.destroy_component` | دالة |
| `ينفرابوت_كلي_فيرسيون` | `infrabot.cli.version` | دالة |
| `ينفرابوت_كلي_ينيت_بروجيكت` | `infrabot.cli.init_project` | دالة |
| `ينفرابوت_وتيلس_بارسينج_يكستراكت_كود_بلوكس` | `infrabot.utils.parsing.extract_code_blocks` | دالة |
| `ينفرابوت_وتيلس_تسجيل_إعداد_سيتوب_تسجيل` | `infrabot.utils.logging_config.setup_logging` | دالة |
| `ينفرابوت_وتيلس_ملف_ذاكرة_مؤقتة_ريكورسيف_هاش` | `infrabot.utils.file_cache.recursive_hash` | دالة |
| `ينفرابوت_وتيلس_ملف_ذاكرة_مؤقتة_ملف_ذاكرة_مؤقتة` | `infrabot.utils.file_cache.file_cache` | دالة |
| `ينفرابوت_وتيلس_ملف_ذاكرة_مؤقتة_هاش_كود` | `infrabot.utils.file_cache.hash_code` | دالة |
| `ينفرابوت_وتيلس_وس_انسخ_اسيتس` | `infrabot.utils.os.copy_assets` | دالة |
| `ينفرابوت_وتيلس_وس_جلب_باكاج_ديريكتوري` | `infrabot.utils.os.get_package_directory` | دالة |
| `ينفرابوت_ي_إعداد_جلب_وبيني_كلينت` | `infrabot.ai.config.get_openai_client` | دالة |
| `ينفرابوت_ي_تشات_تشات_سيسيون` | `infrabot.ai.chat.ChatSession` | دالة |
| `ينفرابوت_ي_تشات_تشات_سيسيون_بدء_تشات` | `infrabot.ai.chat.ChatSession.start_chat` | دالة |
| `ينفرابوت_ي_تيرافورم_جينيراتور_جين_تيرافورم` | `infrabot.ai.terraform_generator.gen_terraform` | دالة |
| `ينفرابوت_ي_تيرافورم_جينيراتور_سجل_تيرافورم_خطأ` | `infrabot.ai.terraform_generator.log_terraform_error` | دالة |
| `ينفرابوت_ي_تيرافورم_جينيراتور_فيكس_تيرافورم` | `infrabot.ai.terraform_generator.fix_terraform` | دالة |
| `ينفرابوت_ي_سوماري_سوماريز_تيرافورم_بلان` | `infrabot.ai.summary.summarize_terraform_plan` | دالة |
| `ينفرابوت_ينفرا_وتيلس_تيرافورم_تيرافورم_غلاف` | `infrabot.infra_utils.terraform.TerraformWrapper` | دالة |
| `ينفرابوت_ينفرا_وتيلس_تيرافورم_تيرافورم_غلاف_ابلي` | `infrabot.infra_utils.terraform.TerraformWrapper.apply` | دالة |
| `ينفرابوت_ينفرا_وتيلس_تيرافورم_تيرافورم_غلاف_بلان` | `infrabot.infra_utils.terraform.TerraformWrapper.plan` | دالة |
| `ينفرابوت_ينفرا_وتيلس_تيرافورم_تيرافورم_غلاف_حمّل_مين_تف_ملف` | `infrabot.infra_utils.terraform.TerraformWrapper.load_main_tf_file` | دالة |
| `ينفرابوت_ينفرا_وتيلس_تيرافورم_تيرافورم_غلاف_ديستروي` | `infrabot.infra_utils.terraform.TerraformWrapper.destroy` | دالة |
| `ينفرابوت_ينفرا_وتيلس_تيرافورم_تيرافورم_غلاف_ساف_مين_تف_ملف` | `infrabot.infra_utils.terraform.TerraformWrapper.save_main_tf_file` | دالة |
| `ينفرابوت_ينفرا_وتيلس_تيرافورم_تيرافورم_غلاف_شغّل_كوماند` | `infrabot.infra_utils.terraform.TerraformWrapper.run_command` | دالة |
| `ينفرابوت_ينفرا_وتيلس_تيرافورم_تيرافورم_غلاف_ينيت` | `infrabot.infra_utils.terraform.TerraformWrapper.init` | دالة |
| `ينفرابوت_ينفرا_وتيلس_كومبونينت_ماناجير_تيرافورم_كومبونينت` | `infrabot.infra_utils.component_manager.TerraformComponent` | دالة |
| `ينفرابوت_ينفرا_وتيلس_كومبونينت_ماناجير_تيرافورم_كومبونينت_فروم_وركدير` | `infrabot.infra_utils.component_manager.TerraformComponent.from_workdir` | دالة |
| `ينفرابوت_ينفرا_وتيلس_كومبونينت_ماناجير_تيرافورم_كومبونينت_ماناجير` | `infrabot.infra_utils.component_manager.TerraformComponentManager` | دالة |
| `ينفرابوت_ينفرا_وتيلس_كومبونينت_ماناجير_تيرافورم_كومبونينت_ماناجير_ساف_كومبونينت` | `infrabot.infra_utils.component_manager.TerraformComponentManager.save_component` | دالة |
| `ينفرابوت_ينفرا_وتيلس_كومبونينت_ماناجير_تيرافورم_كومبونينت_ماناجير_قائمة_كومبونينتس` | `infrabot.infra_utils.component_manager.TerraformComponentManager.list_components` | دالة |
| `ينفرابوت_ينفرا_وتيلس_كومبونينت_ماناجير_تيرافورم_كومبونينت_ماناجير_كلينوب_كومبونينت` | `infrabot.infra_utils.component_manager.TerraformComponentManager.cleanup_component` | دالة |
| `ينفرابوت_ينفرا_وتيلس_كومبونينت_ماناجير_تيرافورم_كومبونينت_ماناجير_كومبونينت_يكسيستس` | `infrabot.infra_utils.component_manager.TerraformComponentManager.component_exists` | دالة |
| `ينفرابوت_ينفرا_وتيلس_كومبونينت_ماناجير_تيرافورم_كومبونينت_ماناجير_ينسور_بروجيكت_ينيتياليزيد` | `infrabot.infra_utils.component_manager.TerraformComponentManager.ensure_project_initialized` | دالة |
| `ينفرابوت_كلي_وركدير` | `infrabot.cli.WORKDIR` | ثابت |
| `ينفرابوت_وتيلس_ملف_ذاكرة_مؤقتة_MAX_DEPTH` | `infrabot.utils.file_cache.MAX_DEPTH` | ثابت |
| `ينفرابوت_ي_إعداد_تيرافورم_FIX_سيستيم_برومبت` | `infrabot.ai.config.TERRAFORM_FIX_SYSTEM_PROMPT` | ثابت |
| `ينفرابوت_ي_إعداد_تيرافورم_سيستيم_برومبت` | `infrabot.ai.config.TERRAFORM_SYSTEM_PROMPT` | ثابت |
| `ينفرابوت_ي_إعداد_لانجفوس_ينابليد` | `infrabot.ai.config.LANGFUSE_ENABLED` | ثابت |
| `ينفرابوت_ي_تيرافورم_جينيراتور_تيرافورم_FIX_سيستيم_برومبت` | `infrabot.ai.terraform_generator.TERRAFORM_FIX_SYSTEM_PROMPT` | ثابت |
| `ينفرابوت_ي_تيرافورم_جينيراتور_تيرافورم_سيستيم_برومبت` | `infrabot.ai.terraform_generator.TERRAFORM_SYSTEM_PROMPT` | ثابت |
| `ينفرابوت_ي_تيرافورم_جينيراتور_لانجفوس_ينابليد` | `infrabot.ai.terraform_generator.LANGFUSE_ENABLED` | ثابت |
