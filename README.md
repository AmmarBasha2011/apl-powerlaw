# مكتبة powerlaw للغة APL

مكتبة powerlaw للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `powerlaw`.

## التثبيت

```
عمار مكتبة تحميل powerlaw
```

أو من داخل مشروعك:

```apl
استورد powerlaw
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `powerlaw`، فلازم تكون متسطبة:

```
pip install powerlaw
```

## الكلمات اللي بتضيفها

**79 عنصراً عربياً** (الدوال: 73، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بويرلاو_إحصاءات_بدف` | `powerlaw.statistics.pdf` | دالة |
| `بويرلاو_إحصاءات_تريم_إلى_مدى` | `powerlaw.statistics.trim_to_range` | دالة |
| `بويرلاو_إحصاءات_كدف` | `powerlaw.statistics.ccdf` | دالة |
| `بويرلاو_إحصاءات_كدف_2` | `powerlaw.statistics.cdf` | دالة |
| `بويرلاو_إحصاءات_لوجليكيليهود_راتيو` | `powerlaw.statistics.loglikelihood_ratio` | دالة |
| `بويرلاو_إحصاءات_نيستيد_لوجليكيليهود_راتيو` | `powerlaw.statistics.nested_loglikelihood_ratio` | دالة |
| `بويرلاو_إحصاءات_هل_ديسكريت` | `powerlaw.statistics.is_discrete` | دالة |
| `بويرلاو_بلوتينج_بلوت_بدف` | `powerlaw.plotting.plot_pdf` | دالة |
| `بويرلاو_بلوتينج_بلوت_كدف` | `powerlaw.plotting.plot_ccdf` | دالة |
| `بويرلاو_بلوتينج_بلوت_كدف_2` | `powerlaw.plotting.plot_cdf` | دالة |
| `بويرلاو_بيانات_برينت_تيست_داتاسيتس` | `powerlaw.data.print_test_datasets` | دالة |
| `بويرلاو_بيانات_بلوت_تيست_داتاسيتس` | `powerlaw.data.plot_test_datasets` | دالة |
| `بويرلاو_بيانات_حمّل_تيست_داتاسيت` | `powerlaw.data.load_test_dataset` | دالة |
| `بويرلاو_ديستريبوتيونس_أسّي` | `powerlaw.distributions.Exponential` | دالة |
| `بويرلاو_ديستريبوتيونس_أسّي_بدف` | `powerlaw.distributions.Exponential.pdf` | دالة |
| `بويرلاو_ديستريبوتيونس_أسّي_جينيرات_ينيتيال_باراميتيرس` | `powerlaw.distributions.Exponential.generate_initial_parameters` | دالة |
| `بويرلاو_ديستريبوتيونس_بوير_لاو` | `powerlaw.distributions.Power_Law` | دالة |
| `بويرلاو_ديستريبوتيونس_بوير_لاو_جينيرات_ينيتيال_باراميتيرس` | `powerlaw.distributions.Power_Law.generate_initial_parameters` | دالة |
| `بويرلاو_ديستريبوتيونس_بوير_لاو_فيت` | `powerlaw.distributions.Power_Law.fit` | دالة |
| `بويرلاو_ديستريبوتيونس_ترونكاتيد_بوير_لاو` | `powerlaw.distributions.Truncated_Power_Law` | دالة |
| `بويرلاو_ديستريبوتيونس_ترونكاتيد_بوير_لاو_جينيرات_ينيتيال_باراميتيرس` | `powerlaw.distributions.Truncated_Power_Law.generate_initial_parameters` | دالة |
| `بويرلاو_ديستريبوتيونس_ديستريبوتيون` | `powerlaw.distributions.Distribution` | دالة |
| `بويرلاو_ديستريبوتيونس_ديستريبوتيون_KS` | `powerlaw.distributions.Distribution.KS` | دالة |
| `بويرلاو_ديستريبوتيونس_ديستريبوتيون_بدف` | `powerlaw.distributions.Distribution.pdf` | دالة |
| `بويرلاو_ديستريبوتيونس_ديستريبوتيون_بلوت_بدف` | `powerlaw.distributions.Distribution.plot_pdf` | دالة |
| `بويرلاو_ديستريبوتيونس_ديستريبوتيون_بلوت_كدف` | `powerlaw.distributions.Distribution.plot_ccdf` | دالة |
| `بويرلاو_ديستريبوتيونس_ديستريبوتيون_بلوت_كدف_2` | `powerlaw.distributions.Distribution.plot_cdf` | دالة |
| `بويرلاو_ديستريبوتيونس_ديستريبوتيون_جينيرات_عشوائي` | `powerlaw.distributions.Distribution.generate_random` | دالة |
| `بويرلاو_ديستريبوتيونس_ديستريبوتيون_جينيرات_ينيتيال_باراميتيرس` | `powerlaw.distributions.Distribution.generate_initial_parameters` | دالة |
| `بويرلاو_ديستريبوتيونس_ديستريبوتيون_ديبوج_باراميتير_ناميس` | `powerlaw.distributions.Distribution.debug_parameter_names` | دالة |
| `بويرلاو_ديستريبوتيونس_ديستريبوتيون_ضبط_باراميتيرس` | `powerlaw.distributions.Distribution.set_parameters` | دالة |
| `بويرلاو_ديستريبوتيونس_ديستريبوتيون_فيت` | `powerlaw.distributions.Distribution.fit` | دالة |
| `بويرلاو_ديستريبوتيونس_ديستريبوتيون_كدف` | `powerlaw.distributions.Distribution.ccdf` | دالة |
| `بويرلاو_ديستريبوتيونس_ديستريبوتيون_كدف_2` | `powerlaw.distributions.Distribution.cdf` | دالة |
| `بويرلاو_ديستريبوتيونس_ديستريبوتيون_كومبوت_ديستانك_ميتريكس` | `powerlaw.distributions.Distribution.compute_distance_metrics` | دالة |
| `بويرلاو_ديستريبوتيونس_ديستريبوتيون_لوجليكيليهودس` | `powerlaw.distributions.Distribution.loglikelihoods` | دالة |
| `بويرلاو_ديستريبوتيونس_ديستريبوتيون_ليكيليهودس` | `powerlaw.distributions.Distribution.likelihoods` | دالة |
| `بويرلاو_ديستريبوتيونس_ديستريبوتيون_ين_مدى` | `powerlaw.distributions.Distribution.in_range` | دالة |
| `بويرلاو_ديستريبوتيونس_ديستريبوتيون_ينيتياليز_باراميتير_رانجيس` | `powerlaw.distributions.Distribution.initialize_parameter_ranges` | دالة |
| `بويرلاو_ديستريبوتيونس_ديستريبوتيون_ينيتياليز_باراميتير_كونسترينتس` | `powerlaw.distributions.Distribution.initialize_parameter_constraints` | دالة |
| `بويرلاو_ديستريبوتيونس_ديستريبوتيون_ينيتياليز_باراميتيرس` | `powerlaw.distributions.Distribution.initialize_parameters` | دالة |
| `بويرلاو_ديستريبوتيونس_ستريتشيد_أسّي` | `powerlaw.distributions.Stretched_Exponential` | دالة |
| `بويرلاو_ديستريبوتيونس_ستريتشيد_أسّي_جينيرات_ينيتيال_باراميتيرس` | `powerlaw.distributions.Stretched_Exponential.generate_initial_parameters` | دالة |
| `بويرلاو_ديستريبوتيونس_لوجنورمال` | `powerlaw.distributions.Lognormal` | دالة |
| `بويرلاو_ديستريبوتيونس_لوجنورمال_بدف` | `powerlaw.distributions.Lognormal.pdf` | دالة |
| `بويرلاو_ديستريبوتيونس_لوجنورمال_بوسيتيف` | `powerlaw.distributions.Lognormal_Positive` | دالة |
| `بويرلاو_ديستريبوتيونس_لوجنورمال_جينيرات_ينيتيال_باراميتيرس` | `powerlaw.distributions.Lognormal.generate_initial_parameters` | دالة |
| `بويرلاو_ديستريبوتيونس_لوجنورمال_كدف` | `powerlaw.distributions.Lognormal.cdf` | دالة |
| `بويرلاو_فونكتيونال_أسّي_ليكيليهودس` | `powerlaw.functional.exponential_likelihoods` | دالة |
| `بويرلاو_فونكتيونال_بوير_لاو_كس_ديستانك` | `powerlaw.functional.power_law_ks_distance` | دالة |
| `بويرلاو_فونكتيونال_بوير_لاو_ليكيليهودس` | `powerlaw.functional.power_law_likelihoods` | دالة |
| `بويرلاو_فونكتيونال_ترونكاتيد_بوير_لاو_ليكيليهودس` | `powerlaw.functional.truncated_power_law_likelihoods` | دالة |
| `بويرلاو_فونكتيونال_جاما_ليكيليهودس` | `powerlaw.functional.gamma_likelihoods` | دالة |
| `بويرلاو_فونكتيونال_جد_كسمين` | `powerlaw.functional.find_xmin` | دالة |
| `بويرلاو_فونكتيونال_ديستريبوتيون_فيت` | `powerlaw.functional.Distribution_Fit` | دالة |
| `بويرلاو_فونكتيونال_ديستريبوتيون_فيت_2` | `powerlaw.functional.distribution_fit` | دالة |
| `بويرلاو_فونكتيونال_ديستريبوتيون_كومبار` | `powerlaw.functional.distribution_compare` | دالة |
| `بويرلاو_فونكتيونال_ستريتشيد_أسّي_ليكيليهودس` | `powerlaw.functional.stretched_exponential_likelihoods` | دالة |
| `بويرلاو_فونكتيونال_لوجنورمال_ليكيليهودس` | `powerlaw.functional.lognormal_likelihoods` | دالة |
| `بويرلاو_فونكتيونال_ليكيليهود_فونكتيون_جينيراتور` | `powerlaw.functional.likelihood_function_generator` | دالة |
| `بويرلاو_فونكتيونال_نيجاتيف_بينوميال_ليكيليهودس` | `powerlaw.functional.negative_binomial_likelihoods` | دالة |
| `بويرلاو_فيتينج_فيت` | `powerlaw.fitting.Fit` | دالة |
| `بويرلاو_فيتينج_فيت_بدف` | `powerlaw.fitting.Fit.pdf` | دالة |
| `بويرلاو_فيتينج_فيت_بلوت_بدف` | `powerlaw.fitting.Fit.plot_pdf` | دالة |
| `بويرلاو_فيتينج_فيت_بلوت_كدف` | `powerlaw.fitting.Fit.plot_ccdf` | دالة |
| `بويرلاو_فيتينج_فيت_بلوت_كدف_2` | `powerlaw.fitting.Fit.plot_cdf` | دالة |
| `بويرلاو_فيتينج_فيت_جد_كسمين` | `powerlaw.fitting.Fit.find_xmin` | دالة |
| `بويرلاو_فيتينج_فيت_ديستريبوتيون_كومبار` | `powerlaw.fitting.Fit.distribution_compare` | دالة |
| `بويرلاو_فيتينج_فيت_كدف` | `powerlaw.fitting.Fit.ccdf` | دالة |
| `بويرلاو_فيتينج_فيت_كدف_2` | `powerlaw.fitting.Fit.cdf` | دالة |
| `بويرلاو_فيتينج_فيت_لوجليكيليهود_راتيو` | `powerlaw.fitting.Fit.loglikelihood_ratio` | دالة |
| `بويرلاو_وتيلس_تشيكونيكوي` | `powerlaw.utils.checkunique` | دالة |
| `بويرلاو_وتيلس_تنصيف_طبّق` | `powerlaw.utils.bisect_map` | دالة |
| `بويرلاو_TEST_داتاسيت_DIR` | `powerlaw.TEST_DATASET_DIR` | ثابت |
| `بويرلاو_باراليل_ونوسيد_CORES` | `powerlaw.PARALLEL_UNUSED_CORES` | ثابت |
| `بويرلاو_باراليل_ينابل` | `powerlaw.PARALLEL_ENABLE` | ثابت |
| `بويرلاو_بيانات_TEST_داتاسيت_DIR` | `powerlaw.data.TEST_DATASET_DIR` | ثابت |
| `بويرلاو_فيتينج_باراليل_ونوسيد_CORES` | `powerlaw.fitting.PARALLEL_UNUSED_CORES` | ثابت |
| `بويرلاو_فيتينج_باراليل_ينابل` | `powerlaw.fitting.PARALLEL_ENABLE` | ثابت |
