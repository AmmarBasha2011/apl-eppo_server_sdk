# مكتبة eppo_server_sdk للغة APL

مكتبة eppo_client للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `eppo_client`.

## التثبيت

```
عمار مكتبة تحميل eppo_server_sdk
```

أو من داخل مشروعك:

```apl
استورد eppo_client
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `eppo_client`، فلازم تكون متسطبة:

```
pip install eppo-server-sdk
```

## الكلمات اللي بتضيفها

**38 عنصراً عربياً** (الدوال: 38، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يبو_كلينت_اسيجنمينت_لوجير` | `eppo_client.AssignmentLogger` | دالة |
| `يبو_كلينت_اسيجنمينت_لوجير_اسيجنمينت_ذاكرة_مؤقتة_لوجير` | `eppo_client.assignment_logger.AssignmentCacheLogger` | دالة |
| `يبو_كلينت_اسيجنمينت_لوجير_اسيجنمينت_ذاكرة_مؤقتة_لوجير_سجل_اسيجنمينت` | `eppo_client.assignment_logger.AssignmentCacheLogger.log_assignment` | دالة |
| `يبو_كلينت_اسيجنمينت_لوجير_اسيجنمينت_ذاكرة_مؤقتة_لوجير_سجل_بانديت_اكتيون` | `eppo_client.assignment_logger.AssignmentCacheLogger.log_bandit_action` | دالة |
| `يبو_كلينت_اسيجنمينت_لوجير_سجل_اسيجنمينت` | `eppo_client.AssignmentLogger.log_assignment` | دالة |
| `يبو_كلينت_اسيجنمينت_لوجير_سجل_بانديت_اكتيون` | `eppo_client.AssignmentLogger.log_bandit_action` | دالة |
| `يبو_كلينت_كلينت_إعداد` | `eppo_client.ClientConfig` | دالة |
| `يبو_كلينت_كونتيكست_اتريبوتيس` | `eppo_client.ContextAttributes` | دالة |
| `يبو_كلينت_كونتيكست_اتريبوتيس_فروم_قاموس` | `eppo_client.ContextAttributes.from_dict` | دالة |
| `يبو_كلينت_كونتيكست_اتريبوتيس_يمبتي` | `eppo_client.ContextAttributes.empty` | دالة |
| `يبو_كلينت_كونفيجوراتيون` | `eppo_client.Configuration` | دالة |
| `يبو_كلينت_كونفيجوراتيون_جلب_أعلام_كونفيجوراتيون` | `eppo_client.Configuration.get_flags_configuration` | دالة |
| `يبو_كلينت_كونفيجوراتيون_جلب_بانديت_مفاتيح` | `eppo_client.Configuration.get_bandit_keys` | دالة |
| `يبو_كلينت_كونفيجوراتيون_جلب_بانديتس_كونفيجوراتيون` | `eppo_client.Configuration.get_bandits_configuration` | دالة |
| `يبو_كلينت_كونفيجوراتيون_جلب_علم_مفاتيح` | `eppo_client.Configuration.get_flag_keys` | دالة |
| `يبو_كلينت_يبو_كلينت` | `eppo_client.EppoClient` | دالة |
| `يبو_كلينت_يبو_كلينت_انتظار_فور_ينيتياليزاتيون` | `eppo_client.EppoClient.wait_for_initialization` | دالة |
| `يبو_كلينت_يبو_كلينت_جلب_بانديت_اكتيون` | `eppo_client.EppoClient.get_bandit_action` | دالة |
| `يبو_كلينت_يبو_كلينت_جلب_بانديت_اكتيون_ديتيلس` | `eppo_client.EppoClient.get_bandit_action_details` | دالة |
| `يبو_كلينت_يبو_كلينت_جلب_بانديت_مفاتيح` | `eppo_client.EppoClient.get_bandit_keys` | دالة |
| `يبو_كلينت_يبو_كلينت_جلب_بولين_اسيجنمينت` | `eppo_client.EppoClient.get_boolean_assignment` | دالة |
| `يبو_كلينت_يبو_كلينت_جلب_بولين_اسيجنمينت_ديتيلس` | `eppo_client.EppoClient.get_boolean_assignment_details` | دالة |
| `يبو_كلينت_يبو_كلينت_جلب_جسون_اسيجنمينت` | `eppo_client.EppoClient.get_json_assignment` | دالة |
| `يبو_كلينت_يبو_كلينت_جلب_جسون_اسيجنمينت_ديتيلس` | `eppo_client.EppoClient.get_json_assignment_details` | دالة |
| `يبو_كلينت_يبو_كلينت_جلب_علم_مفاتيح` | `eppo_client.EppoClient.get_flag_keys` | دالة |
| `يبو_كلينت_يبو_كلينت_جلب_كونفيجوراتيون` | `eppo_client.EppoClient.get_configuration` | دالة |
| `يبو_كلينت_يبو_كلينت_جلب_نص_اسيجنمينت` | `eppo_client.EppoClient.get_string_assignment` | دالة |
| `يبو_كلينت_يبو_كلينت_جلب_نص_اسيجنمينت_ديتيلس` | `eppo_client.EppoClient.get_string_assignment_details` | دالة |
| `يبو_كلينت_يبو_كلينت_جلب_نوميريك_اسيجنمينت` | `eppo_client.EppoClient.get_numeric_assignment` | دالة |
| `يبو_كلينت_يبو_كلينت_جلب_نوميريك_اسيجنمينت_ديتيلس` | `eppo_client.EppoClient.get_numeric_assignment_details` | دالة |
| `يبو_كلينت_يبو_كلينت_جلب_ينتيجير_اسيجنمينت` | `eppo_client.EppoClient.get_integer_assignment` | دالة |
| `يبو_كلينت_يبو_كلينت_جلب_ينتيجير_اسيجنمينت_ديتيلس` | `eppo_client.EppoClient.get_integer_assignment_details` | دالة |
| `يبو_كلينت_يبو_كلينت_شوتدون` | `eppo_client.EppoClient.shutdown` | دالة |
| `يبو_كلينت_يبو_كلينت_ضبط_كونفيجوراتيون` | `eppo_client.EppoClient.set_configuration` | دالة |
| `يبو_كلينت_يبو_كلينت_ضبط_هل_جراسيفول_نمط` | `eppo_client.EppoClient.set_is_graceful_mode` | دالة |
| `يبو_كلينت_يبو_كلينت_هل_ينيتياليزيد` | `eppo_client.EppoClient.is_initialized` | دالة |
| `يبو_كلينت_يفالواتيون_نتيجة` | `eppo_client.EvaluationResult` | دالة |
| `يبو_كلينت_يفالواتيون_نتيجة_إلى_نص` | `eppo_client.EvaluationResult.to_string` | دالة |
