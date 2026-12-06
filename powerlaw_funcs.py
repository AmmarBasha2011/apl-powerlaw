"""مولّد تلقائياً — مكتبة powerlaw لـ APL.

مكتبة powerlaw للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية powerlaw، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POWERLAW_FUNCS = {
    "بويرلاو_إحصاءات_بدف": "powerlaw.statistics.pdf",
    "بويرلاو_إحصاءات_تريم_إلى_مدى": "powerlaw.statistics.trim_to_range",
    "بويرلاو_إحصاءات_كدف": "powerlaw.statistics.ccdf",
    "بويرلاو_إحصاءات_كدف_2": "powerlaw.statistics.cdf",
    "بويرلاو_إحصاءات_لوجليكيليهود_راتيو": "powerlaw.statistics.loglikelihood_ratio",
    "بويرلاو_إحصاءات_نيستيد_لوجليكيليهود_راتيو": "powerlaw.statistics.nested_loglikelihood_ratio",
    "بويرلاو_إحصاءات_هل_ديسكريت": "powerlaw.statistics.is_discrete",
    "بويرلاو_بلوتينج_بلوت_بدف": "powerlaw.plotting.plot_pdf",
    "بويرلاو_بلوتينج_بلوت_كدف": "powerlaw.plotting.plot_ccdf",
    "بويرلاو_بلوتينج_بلوت_كدف_2": "powerlaw.plotting.plot_cdf",
    "بويرلاو_بيانات_برينت_تيست_داتاسيتس": "powerlaw.data.print_test_datasets",
    "بويرلاو_بيانات_بلوت_تيست_داتاسيتس": "powerlaw.data.plot_test_datasets",
    "بويرلاو_بيانات_حمّل_تيست_داتاسيت": "powerlaw.data.load_test_dataset",
    "بويرلاو_ديستريبوتيونس_أسّي": "powerlaw.distributions.Exponential",
    "بويرلاو_ديستريبوتيونس_أسّي_بدف": "powerlaw.distributions.Exponential.pdf",
    "بويرلاو_ديستريبوتيونس_أسّي_جينيرات_ينيتيال_باراميتيرس": "powerlaw.distributions.Exponential.generate_initial_parameters",
    "بويرلاو_ديستريبوتيونس_بوير_لاو": "powerlaw.distributions.Power_Law",
    "بويرلاو_ديستريبوتيونس_بوير_لاو_جينيرات_ينيتيال_باراميتيرس": "powerlaw.distributions.Power_Law.generate_initial_parameters",
    "بويرلاو_ديستريبوتيونس_بوير_لاو_فيت": "powerlaw.distributions.Power_Law.fit",
    "بويرلاو_ديستريبوتيونس_ترونكاتيد_بوير_لاو": "powerlaw.distributions.Truncated_Power_Law",
    "بويرلاو_ديستريبوتيونس_ترونكاتيد_بوير_لاو_جينيرات_ينيتيال_باراميتيرس": "powerlaw.distributions.Truncated_Power_Law.generate_initial_parameters",
    "بويرلاو_ديستريبوتيونس_ديستريبوتيون": "powerlaw.distributions.Distribution",
    "بويرلاو_ديستريبوتيونس_ديستريبوتيون_KS": "powerlaw.distributions.Distribution.KS",
    "بويرلاو_ديستريبوتيونس_ديستريبوتيون_بدف": "powerlaw.distributions.Distribution.pdf",
    "بويرلاو_ديستريبوتيونس_ديستريبوتيون_بلوت_بدف": "powerlaw.distributions.Distribution.plot_pdf",
    "بويرلاو_ديستريبوتيونس_ديستريبوتيون_بلوت_كدف": "powerlaw.distributions.Distribution.plot_ccdf",
    "بويرلاو_ديستريبوتيونس_ديستريبوتيون_بلوت_كدف_2": "powerlaw.distributions.Distribution.plot_cdf",
    "بويرلاو_ديستريبوتيونس_ديستريبوتيون_جينيرات_عشوائي": "powerlaw.distributions.Distribution.generate_random",
    "بويرلاو_ديستريبوتيونس_ديستريبوتيون_جينيرات_ينيتيال_باراميتيرس": "powerlaw.distributions.Distribution.generate_initial_parameters",
    "بويرلاو_ديستريبوتيونس_ديستريبوتيون_ديبوج_باراميتير_ناميس": "powerlaw.distributions.Distribution.debug_parameter_names",
    "بويرلاو_ديستريبوتيونس_ديستريبوتيون_ضبط_باراميتيرس": "powerlaw.distributions.Distribution.set_parameters",
    "بويرلاو_ديستريبوتيونس_ديستريبوتيون_فيت": "powerlaw.distributions.Distribution.fit",
    "بويرلاو_ديستريبوتيونس_ديستريبوتيون_كدف": "powerlaw.distributions.Distribution.ccdf",
    "بويرلاو_ديستريبوتيونس_ديستريبوتيون_كدف_2": "powerlaw.distributions.Distribution.cdf",
    "بويرلاو_ديستريبوتيونس_ديستريبوتيون_كومبوت_ديستانك_ميتريكس": "powerlaw.distributions.Distribution.compute_distance_metrics",
    "بويرلاو_ديستريبوتيونس_ديستريبوتيون_لوجليكيليهودس": "powerlaw.distributions.Distribution.loglikelihoods",
    "بويرلاو_ديستريبوتيونس_ديستريبوتيون_ليكيليهودس": "powerlaw.distributions.Distribution.likelihoods",
    "بويرلاو_ديستريبوتيونس_ديستريبوتيون_ين_مدى": "powerlaw.distributions.Distribution.in_range",
    "بويرلاو_ديستريبوتيونس_ديستريبوتيون_ينيتياليز_باراميتير_رانجيس": "powerlaw.distributions.Distribution.initialize_parameter_ranges",
    "بويرلاو_ديستريبوتيونس_ديستريبوتيون_ينيتياليز_باراميتير_كونسترينتس": "powerlaw.distributions.Distribution.initialize_parameter_constraints",
    "بويرلاو_ديستريبوتيونس_ديستريبوتيون_ينيتياليز_باراميتيرس": "powerlaw.distributions.Distribution.initialize_parameters",
    "بويرلاو_ديستريبوتيونس_ستريتشيد_أسّي": "powerlaw.distributions.Stretched_Exponential",
    "بويرلاو_ديستريبوتيونس_ستريتشيد_أسّي_جينيرات_ينيتيال_باراميتيرس": "powerlaw.distributions.Stretched_Exponential.generate_initial_parameters",
    "بويرلاو_ديستريبوتيونس_لوجنورمال": "powerlaw.distributions.Lognormal",
    "بويرلاو_ديستريبوتيونس_لوجنورمال_بدف": "powerlaw.distributions.Lognormal.pdf",
    "بويرلاو_ديستريبوتيونس_لوجنورمال_بوسيتيف": "powerlaw.distributions.Lognormal_Positive",
    "بويرلاو_ديستريبوتيونس_لوجنورمال_جينيرات_ينيتيال_باراميتيرس": "powerlaw.distributions.Lognormal.generate_initial_parameters",
    "بويرلاو_ديستريبوتيونس_لوجنورمال_كدف": "powerlaw.distributions.Lognormal.cdf",
    "بويرلاو_فونكتيونال_أسّي_ليكيليهودس": "powerlaw.functional.exponential_likelihoods",
    "بويرلاو_فونكتيونال_بوير_لاو_كس_ديستانك": "powerlaw.functional.power_law_ks_distance",
    "بويرلاو_فونكتيونال_بوير_لاو_ليكيليهودس": "powerlaw.functional.power_law_likelihoods",
    "بويرلاو_فونكتيونال_ترونكاتيد_بوير_لاو_ليكيليهودس": "powerlaw.functional.truncated_power_law_likelihoods",
    "بويرلاو_فونكتيونال_جاما_ليكيليهودس": "powerlaw.functional.gamma_likelihoods",
    "بويرلاو_فونكتيونال_جد_كسمين": "powerlaw.functional.find_xmin",
    "بويرلاو_فونكتيونال_ديستريبوتيون_فيت": "powerlaw.functional.Distribution_Fit",
    "بويرلاو_فونكتيونال_ديستريبوتيون_فيت_2": "powerlaw.functional.distribution_fit",
    "بويرلاو_فونكتيونال_ديستريبوتيون_كومبار": "powerlaw.functional.distribution_compare",
    "بويرلاو_فونكتيونال_ستريتشيد_أسّي_ليكيليهودس": "powerlaw.functional.stretched_exponential_likelihoods",
    "بويرلاو_فونكتيونال_لوجنورمال_ليكيليهودس": "powerlaw.functional.lognormal_likelihoods",
    "بويرلاو_فونكتيونال_ليكيليهود_فونكتيون_جينيراتور": "powerlaw.functional.likelihood_function_generator",
    "بويرلاو_فونكتيونال_نيجاتيف_بينوميال_ليكيليهودس": "powerlaw.functional.negative_binomial_likelihoods",
    "بويرلاو_فيتينج_فيت": "powerlaw.fitting.Fit",
    "بويرلاو_فيتينج_فيت_بدف": "powerlaw.fitting.Fit.pdf",
    "بويرلاو_فيتينج_فيت_بلوت_بدف": "powerlaw.fitting.Fit.plot_pdf",
    "بويرلاو_فيتينج_فيت_بلوت_كدف": "powerlaw.fitting.Fit.plot_ccdf",
    "بويرلاو_فيتينج_فيت_بلوت_كدف_2": "powerlaw.fitting.Fit.plot_cdf",
    "بويرلاو_فيتينج_فيت_جد_كسمين": "powerlaw.fitting.Fit.find_xmin",
    "بويرلاو_فيتينج_فيت_ديستريبوتيون_كومبار": "powerlaw.fitting.Fit.distribution_compare",
    "بويرلاو_فيتينج_فيت_كدف": "powerlaw.fitting.Fit.ccdf",
    "بويرلاو_فيتينج_فيت_كدف_2": "powerlaw.fitting.Fit.cdf",
    "بويرلاو_فيتينج_فيت_لوجليكيليهود_راتيو": "powerlaw.fitting.Fit.loglikelihood_ratio",
    "بويرلاو_وتيلس_تشيكونيكوي": "powerlaw.utils.checkunique",
    "بويرلاو_وتيلس_تنصيف_طبّق": "powerlaw.utils.bisect_map",
}

POWERLAW_CONSTS = {
    "بويرلاو_TEST_داتاسيت_DIR": "powerlaw.TEST_DATASET_DIR",
    "بويرلاو_باراليل_ونوسيد_CORES": "powerlaw.PARALLEL_UNUSED_CORES",
    "بويرلاو_باراليل_ينابل": "powerlaw.PARALLEL_ENABLE",
    "بويرلاو_بيانات_TEST_داتاسيت_DIR": "powerlaw.data.TEST_DATASET_DIR",
    "بويرلاو_فيتينج_باراليل_ونوسيد_CORES": "powerlaw.fitting.PARALLEL_UNUSED_CORES",
    "بويرلاو_فيتينج_باراليل_ينابل": "powerlaw.fitting.PARALLEL_ENABLE",
}

IMPORT_MODULES = ['powerlaw', 'powerlaw.data', 'powerlaw.distributions', 'powerlaw.fitting', 'powerlaw.functional', 'powerlaw.plotting', 'powerlaw.statistics', 'powerlaw.utils']
IMPORT_CHECK = r"(?<![\w.])(?:powerlaw)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POWERLAW_HELP = [
    "# powerlaw - مكتبة powerlaw للغة APL",
]

_POWERLAW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _powerlaw_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POWERLAW_CONSTS:
        return POWERLAW_CONSTS[word]
    if word in POWERLAW_FUNCS:
        return POWERLAW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POWERLAW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POWERLAW_TOKEN.sub(_powerlaw_replace, text)
