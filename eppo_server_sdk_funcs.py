"""مولّد تلقائياً — مكتبة eppo_server_sdk لـ APL.

مكتبة eppo_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية eppo_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EPPO_SERVER_SDK_FUNCS = {
    "يبو_كلينت_اسيجنمينت_لوجير": "eppo_client.AssignmentLogger",
    "يبو_كلينت_اسيجنمينت_لوجير_اسيجنمينت_ذاكرة_مؤقتة_لوجير": "eppo_client.assignment_logger.AssignmentCacheLogger",
    "يبو_كلينت_اسيجنمينت_لوجير_اسيجنمينت_ذاكرة_مؤقتة_لوجير_سجل_اسيجنمينت": "eppo_client.assignment_logger.AssignmentCacheLogger.log_assignment",
    "يبو_كلينت_اسيجنمينت_لوجير_اسيجنمينت_ذاكرة_مؤقتة_لوجير_سجل_بانديت_اكتيون": "eppo_client.assignment_logger.AssignmentCacheLogger.log_bandit_action",
    "يبو_كلينت_اسيجنمينت_لوجير_سجل_اسيجنمينت": "eppo_client.AssignmentLogger.log_assignment",
    "يبو_كلينت_اسيجنمينت_لوجير_سجل_بانديت_اكتيون": "eppo_client.AssignmentLogger.log_bandit_action",
    "يبو_كلينت_كلينت_إعداد": "eppo_client.ClientConfig",
    "يبو_كلينت_كونتيكست_اتريبوتيس": "eppo_client.ContextAttributes",
    "يبو_كلينت_كونتيكست_اتريبوتيس_فروم_قاموس": "eppo_client.ContextAttributes.from_dict",
    "يبو_كلينت_كونتيكست_اتريبوتيس_يمبتي": "eppo_client.ContextAttributes.empty",
    "يبو_كلينت_كونفيجوراتيون": "eppo_client.Configuration",
    "يبو_كلينت_كونفيجوراتيون_جلب_أعلام_كونفيجوراتيون": "eppo_client.Configuration.get_flags_configuration",
    "يبو_كلينت_كونفيجوراتيون_جلب_بانديت_مفاتيح": "eppo_client.Configuration.get_bandit_keys",
    "يبو_كلينت_كونفيجوراتيون_جلب_بانديتس_كونفيجوراتيون": "eppo_client.Configuration.get_bandits_configuration",
    "يبو_كلينت_كونفيجوراتيون_جلب_علم_مفاتيح": "eppo_client.Configuration.get_flag_keys",
    "يبو_كلينت_يبو_كلينت": "eppo_client.EppoClient",
    "يبو_كلينت_يبو_كلينت_انتظار_فور_ينيتياليزاتيون": "eppo_client.EppoClient.wait_for_initialization",
    "يبو_كلينت_يبو_كلينت_جلب_بانديت_اكتيون": "eppo_client.EppoClient.get_bandit_action",
    "يبو_كلينت_يبو_كلينت_جلب_بانديت_اكتيون_ديتيلس": "eppo_client.EppoClient.get_bandit_action_details",
    "يبو_كلينت_يبو_كلينت_جلب_بانديت_مفاتيح": "eppo_client.EppoClient.get_bandit_keys",
    "يبو_كلينت_يبو_كلينت_جلب_بولين_اسيجنمينت": "eppo_client.EppoClient.get_boolean_assignment",
    "يبو_كلينت_يبو_كلينت_جلب_بولين_اسيجنمينت_ديتيلس": "eppo_client.EppoClient.get_boolean_assignment_details",
    "يبو_كلينت_يبو_كلينت_جلب_جسون_اسيجنمينت": "eppo_client.EppoClient.get_json_assignment",
    "يبو_كلينت_يبو_كلينت_جلب_جسون_اسيجنمينت_ديتيلس": "eppo_client.EppoClient.get_json_assignment_details",
    "يبو_كلينت_يبو_كلينت_جلب_علم_مفاتيح": "eppo_client.EppoClient.get_flag_keys",
    "يبو_كلينت_يبو_كلينت_جلب_كونفيجوراتيون": "eppo_client.EppoClient.get_configuration",
    "يبو_كلينت_يبو_كلينت_جلب_نص_اسيجنمينت": "eppo_client.EppoClient.get_string_assignment",
    "يبو_كلينت_يبو_كلينت_جلب_نص_اسيجنمينت_ديتيلس": "eppo_client.EppoClient.get_string_assignment_details",
    "يبو_كلينت_يبو_كلينت_جلب_نوميريك_اسيجنمينت": "eppo_client.EppoClient.get_numeric_assignment",
    "يبو_كلينت_يبو_كلينت_جلب_نوميريك_اسيجنمينت_ديتيلس": "eppo_client.EppoClient.get_numeric_assignment_details",
    "يبو_كلينت_يبو_كلينت_جلب_ينتيجير_اسيجنمينت": "eppo_client.EppoClient.get_integer_assignment",
    "يبو_كلينت_يبو_كلينت_جلب_ينتيجير_اسيجنمينت_ديتيلس": "eppo_client.EppoClient.get_integer_assignment_details",
    "يبو_كلينت_يبو_كلينت_شوتدون": "eppo_client.EppoClient.shutdown",
    "يبو_كلينت_يبو_كلينت_ضبط_كونفيجوراتيون": "eppo_client.EppoClient.set_configuration",
    "يبو_كلينت_يبو_كلينت_ضبط_هل_جراسيفول_نمط": "eppo_client.EppoClient.set_is_graceful_mode",
    "يبو_كلينت_يبو_كلينت_هل_ينيتياليزيد": "eppo_client.EppoClient.is_initialized",
    "يبو_كلينت_يفالواتيون_نتيجة": "eppo_client.EvaluationResult",
    "يبو_كلينت_يفالواتيون_نتيجة_إلى_نص": "eppo_client.EvaluationResult.to_string",
}

EPPO_SERVER_SDK_CONSTS = {
}

IMPORT_MODULES = ['eppo_client', 'eppo_client.assignment_logger']
IMPORT_CHECK = r"(?<![\w.])(?:eppo_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EPPO_SERVER_SDK_HELP = [
    "# eppo_server_sdk - مكتبة eppo_client للغة APL",
]

_EPPO_SERVER_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _eppo_server_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EPPO_SERVER_SDK_CONSTS:
        return EPPO_SERVER_SDK_CONSTS[word]
    if word in EPPO_SERVER_SDK_FUNCS:
        return EPPO_SERVER_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EPPO_SERVER_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EPPO_SERVER_SDK_TOKEN.sub(_eppo_server_sdk_replace, text)
