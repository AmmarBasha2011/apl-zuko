"""مولّد تلقائياً — مكتبة zuko لـ APL.

مكتبة zuko للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية zuko، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZUKO_FUNCS = {
    "زوكو_بيسيان_بيسيان_موديل": "zuko.bayesian.BayesianModel",
    "زوكو_بيسيان_بيسيان_موديل_ريباراميتيريز": "zuko.bayesian.BayesianModel.reparameterize",
    "زوكو_بيسيان_بيسيان_موديل_عينة_بارامس": "zuko.bayesian.BayesianModel.sample_params",
    "زوكو_بيسيان_بيسيان_موديل_عينة_موديل": "zuko.bayesian.BayesianModel.sample_model",
    "زوكو_بيسيان_بيسيان_موديل_فوروارد": "zuko.bayesian.BayesianModel.forward",
    "زوكو_بيسيان_بيسيان_موديل_كل_ديفيرجينك": "zuko.bayesian.BayesianModel.kl_divergence",
    "زوكو_ترانسفورمس_LU_لينير_ترانسفورم": "zuko.transforms.LULinearTransform",
    "زوكو_ترانسفورمس_LU_لينير_ترانسفورم_سجل_ابس_ديت_جاكوبيان": "zuko.transforms.LULinearTransform.log_abs_det_jacobian",
    "زوكو_ترانسفورمس_SOS_كثير_حدود_ترانسفورم": "zuko.transforms.SOSPolynomialTransform",
    "زوكو_ترانسفورمس_SOS_كثير_حدود_ترانسفورم_ج": "zuko.transforms.SOSPolynomialTransform.g",
    "زوكو_ترانسفورمس_اديتيف_ترانسفورم": "zuko.transforms.AdditiveTransform",
    "زوكو_ترانسفورمس_اديتيف_ترانسفورم_سجل_ابس_ديت_جاكوبيان": "zuko.transforms.AdditiveTransform.log_abs_det_jacobian",
    "زوكو_ترانسفورمس_اوتوريجريسيف_ترانسفورم": "zuko.transforms.AutoregressiveTransform",
    "زوكو_ترانسفورمس_اوتوريجريسيف_ترانسفورم_استدعاء_اند_لادج": "zuko.transforms.AutoregressiveTransform.call_and_ladj",
    "زوكو_ترانسفورمس_اوتوريجريسيف_ترانسفورم_سجل_ابس_ديت_جاكوبيان": "zuko.transforms.AutoregressiveTransform.log_abs_det_jacobian",
    "زوكو_ترانسفورمس_باونديد_بيرنستين_ترانسفورم": "zuko.transforms.BoundedBernsteinTransform",
    "زوكو_ترانسفورمس_بيرموتاتيون_ترانسفورم": "zuko.transforms.PermutationTransform",
    "زوكو_ترانسفورمس_بيرموتاتيون_ترانسفورم_سجل_ابس_ديت_جاكوبيان": "zuko.transforms.PermutationTransform.log_abs_det_jacobian",
    "زوكو_ترانسفورمس_بيرنستين_ترانسفورم": "zuko.transforms.BernsteinTransform",
    "زوكو_ترانسفورمس_بيرنستين_ترانسفورم_ف": "zuko.transforms.BernsteinTransform.f",
    "زوكو_ترانسفورمس_جاوسيانيزاتيون_ترانسفورم": "zuko.transforms.GaussianizationTransform",
    "زوكو_ترانسفورمس_جاوسيانيزاتيون_ترانسفورم_ف": "zuko.transforms.GaussianizationTransform.f",
    "زوكو_ترانسفورمس_ديبيندينت_ترانسفورم": "zuko.transforms.DependentTransform",
    "زوكو_ترانسفورمس_ديبيندينت_ترانسفورم_استدعاء_اند_لادج": "zuko.transforms.DependentTransform.call_and_ladj",
    "زوكو_ترانسفورمس_ديبيندينت_ترانسفورم_سجل_ابس_ديت_جاكوبيان": "zuko.transforms.DependentTransform.log_abs_det_jacobian",
    "زوكو_ترانسفورمس_ديبيندينت_ترانسفورم_فوروارد_شاب": "zuko.transforms.DependentTransform.forward_shape",
    "زوكو_ترانسفورمس_ديبيندينت_ترانسفورم_ينفيرس_شاب": "zuko.transforms.DependentTransform.inverse_shape",
    "زوكو_ترانسفورمس_روتاتيون_ترانسفورم": "zuko.transforms.RotationTransform",
    "زوكو_ترانسفورمس_روتاتيون_ترانسفورم_سجل_ابس_ديت_جاكوبيان": "zuko.transforms.RotationTransform.log_abs_det_jacobian",
    "زوكو_ترانسفورمس_سوفتكليب_ترانسفورم": "zuko.transforms.SoftclipTransform",
    "زوكو_ترانسفورمس_سوفتكليب_ترانسفورم_سجل_ابس_ديت_جاكوبيان": "zuko.transforms.SoftclipTransform.log_abs_det_jacobian",
    "زوكو_ترانسفورمس_سيجنيد_بوير_ترانسفورم": "zuko.transforms.SignedPowerTransform",
    "زوكو_ترانسفورمس_سيجنيد_بوير_ترانسفورم_سجل_ابس_ديت_جاكوبيان": "zuko.transforms.SignedPowerTransform.log_abs_det_jacobian",
    "زوكو_ترانسفورمس_سيركولار_شيفت_ترانسفورم": "zuko.transforms.CircularShiftTransform",
    "زوكو_ترانسفورمس_سيركولار_شيفت_ترانسفورم_سجل_ابس_ديت_جاكوبيان": "zuko.transforms.CircularShiftTransform.log_abs_det_jacobian",
    "زوكو_ترانسفورمس_سين_ترانسفورم": "zuko.transforms.SinTransform",
    "زوكو_ترانسفورمس_سين_ترانسفورم_سجل_ابس_ديت_جاكوبيان": "zuko.transforms.SinTransform.log_abs_det_jacobian",
    "زوكو_ترانسفورمس_فري_فورم_جاكوبيان_ترانسفورم": "zuko.transforms.FreeFormJacobianTransform",
    "زوكو_ترانسفورمس_فري_فورم_جاكوبيان_ترانسفورم_استدعاء_اند_لادج": "zuko.transforms.FreeFormJacobianTransform.call_and_ladj",
    "زوكو_ترانسفورمس_فري_فورم_جاكوبيان_ترانسفورم_سجل_ابس_ديت_جاكوبيان": "zuko.transforms.FreeFormJacobianTransform.log_abs_det_jacobian",
    "زوكو_ترانسفورمس_كاوبلينج_ترانسفورم": "zuko.transforms.CouplingTransform",
    "زوكو_ترانسفورمس_كاوبلينج_ترانسفورم_استدعاء_اند_لادج": "zuko.transforms.CouplingTransform.call_and_ladj",
    "زوكو_ترانسفورمس_كاوبلينج_ترانسفورم_سجل_ابس_ديت_جاكوبيان": "zuko.transforms.CouplingTransform.log_abs_det_jacobian",
    "زوكو_ترانسفورمس_كاوبلينج_ترانسفورم_قسّم": "zuko.transforms.CouplingTransform.split",
    "زوكو_ترانسفورمس_كاوبلينج_ترانسفورم_ميرج": "zuko.transforms.CouplingTransform.merge",
    "زوكو_ترانسفورمس_كوس_ترانسفورم": "zuko.transforms.CosTransform",
    "زوكو_ترانسفورمس_كوس_ترانسفورم_سجل_ابس_ديت_جاكوبيان": "zuko.transforms.CosTransform.log_abs_det_jacobian",
    "زوكو_ترانسفورمس_كومبوسيد_ترانسفورم": "zuko.transforms.ComposedTransform",
    "زوكو_ترانسفورمس_كومبوسيد_ترانسفورم_استدعاء_اند_لادج": "zuko.transforms.ComposedTransform.call_and_ladj",
    "زوكو_ترانسفورمس_كومبوسيد_ترانسفورم_سجل_ابس_ديت_جاكوبيان": "zuko.transforms.ComposedTransform.log_abs_det_jacobian",
    "زوكو_ترانسفورمس_كومبوسيد_ترانسفورم_فوروارد_شاب": "zuko.transforms.ComposedTransform.forward_shape",
    "زوكو_ترانسفورمس_كومبوسيد_ترانسفورم_ينفيرس_شاب": "zuko.transforms.ComposedTransform.inverse_shape",
    "زوكو_ترانسفورمس_مونوتونيك_RQS_ترانسفورم": "zuko.transforms.MonotonicRQSTransform",
    "زوكو_ترانسفورمس_مونوتونيك_RQS_ترانسفورم_استدعاء_اند_لادج": "zuko.transforms.MonotonicRQSTransform.call_and_ladj",
    "زوكو_ترانسفورمس_مونوتونيك_RQS_ترانسفورم_بين": "zuko.transforms.MonotonicRQSTransform.bin",
    "زوكو_ترانسفورمس_مونوتونيك_RQS_ترانسفورم_سجل_ابس_ديت_جاكوبيان": "zuko.transforms.MonotonicRQSTransform.log_abs_det_jacobian",
    "زوكو_ترانسفورمس_مونوتونيك_RQS_ترانسفورم_سيرتشسورتيد": "zuko.transforms.MonotonicRQSTransform.searchsorted",
    "زوكو_ترانسفورمس_مونوتونيك_افين_ترانسفورم": "zuko.transforms.MonotonicAffineTransform",
    "زوكو_ترانسفورمس_مونوتونيك_افين_ترانسفورم_سجل_ابس_ديت_جاكوبيان": "zuko.transforms.MonotonicAffineTransform.log_abs_det_jacobian",
    "زوكو_ترانسفورمس_مونوتونيك_ترانسفورم": "zuko.transforms.MonotonicTransform",
    "زوكو_ترانسفورمس_مونوتونيك_ترانسفورم_استدعاء_اند_لادج": "zuko.transforms.MonotonicTransform.call_and_ladj",
    "زوكو_ترانسفورمس_مونوتونيك_ترانسفورم_سجل_ابس_ديت_جاكوبيان": "zuko.transforms.MonotonicTransform.log_abs_det_jacobian",
    "زوكو_ترانسفورمس_ونكونسترينيد_مونوتونيك_ترانسفورم": "zuko.transforms.UnconstrainedMonotonicTransform",
    "زوكو_ترانسفورمس_ونكونسترينيد_مونوتونيك_ترانسفورم_استدعاء_اند_لادج": "zuko.transforms.UnconstrainedMonotonicTransform.call_and_ladj",
    "زوكو_ترانسفورمس_ونكونسترينيد_مونوتونيك_ترانسفورم_سجل_ابس_ديت_جاكوبيان": "zuko.transforms.UnconstrainedMonotonicTransform.log_abs_det_jacobian",
    "زوكو_ترانسفورمس_ونكونسترينيد_مونوتونيك_ترانسفورم_ف": "zuko.transforms.UnconstrainedMonotonicTransform.f",
    "زوكو_ترانسفورمس_يدينتيتي_ترانسفورم": "zuko.transforms.IdentityTransform",
    "زوكو_ترانسفورمس_يدينتيتي_ترانسفورم_سجل_ابس_ديت_جاكوبيان": "zuko.transforms.IdentityTransform.log_abs_det_jacobian",
    "زوكو_ديستريبوتيونس_بوكس_ونيفورم": "zuko.distributions.BoxUniform",
    "زوكو_ديستريبوتيونس_بوكس_ونيفورم_يكسباند": "zuko.distributions.BoxUniform.expand",
    "زوكو_ديستريبوتيونس_ترانسفورميد_ونيفورم": "zuko.distributions.TransformedUniform",
    "زوكو_ديستريبوتيونس_ترانسفورميد_ونيفورم_يكسباند": "zuko.distributions.TransformedUniform.expand",
    "زوكو_ديستريبوتيونس_ترونكاتيد": "zuko.distributions.Truncated",
    "زوكو_ديستريبوتيونس_ترونكاتيد_رسامبل": "zuko.distributions.Truncated.rsample",
    "زوكو_ديستريبوتيونس_ترونكاتيد_سجل_بروب": "zuko.distributions.Truncated.log_prob",
    "زوكو_ديستريبوتيونس_ترونكاتيد_كدف": "zuko.distributions.Truncated.cdf",
    "زوكو_ديستريبوتيونس_ترونكاتيد_يكسباند": "zuko.distributions.Truncated.expand",
    "زوكو_ديستريبوتيونس_توب_K": "zuko.distributions.TopK",
    "زوكو_ديستريبوتيونس_توب_K_سجل_بروب": "zuko.distributions.TopK.log_prob",
    "زوكو_ديستريبوتيونس_توب_K_عينة": "zuko.distributions.TopK.sample",
    "زوكو_ديستريبوتيونس_توب_K_يكسباند": "zuko.distributions.TopK.expand",
    "زوكو_ديستريبوتيونس_جوينت": "zuko.distributions.Joint",
    "زوكو_ديستريبوتيونس_جوينت_رسامبل": "zuko.distributions.Joint.rsample",
    "زوكو_ديستريبوتيونس_جوينت_سجل_بروب": "zuko.distributions.Joint.log_prob",
    "زوكو_ديستريبوتيونس_جوينت_يكسباند": "zuko.distributions.Joint.expand",
    "زوكو_ديستريبوتيونس_جينيراليزيد_نورمال": "zuko.distributions.GeneralizedNormal",
    "زوكو_ديستريبوتيونس_جينيراليزيد_نورمال_رسامبل": "zuko.distributions.GeneralizedNormal.rsample",
    "زوكو_ديستريبوتيونس_جينيراليزيد_نورمال_سجل_بروب": "zuko.distributions.GeneralizedNormal.log_prob",
    "زوكو_ديستريبوتيونس_جينيراليزيد_نورمال_يكسباند": "zuko.distributions.GeneralizedNormal.expand",
    "زوكو_ديستريبوتيونس_دياج_نورمال": "zuko.distributions.DiagNormal",
    "زوكو_ديستريبوتيونس_دياج_نورمال_يكسباند": "zuko.distributions.DiagNormal.expand",
    "زوكو_ديستريبوتيونس_رتّب": "zuko.distributions.Sort",
    "زوكو_ديستريبوتيونس_رتّب_سجل_بروب": "zuko.distributions.Sort.log_prob",
    "زوكو_ديستريبوتيونس_رتّب_عينة": "zuko.distributions.Sort.sample",
    "زوكو_ديستريبوتيونس_رتّب_يكسباند": "zuko.distributions.Sort.expand",
    "زوكو_ديستريبوتيونس_ماكسيموم": "zuko.distributions.Maximum",
    "زوكو_ديستريبوتيونس_ماكسيموم_يكسباند": "zuko.distributions.Maximum.expand",
    "زوكو_ديستريبوتيونس_ميكستور": "zuko.distributions.Mixture",
    "زوكو_ديستريبوتيونس_ميكستور_سجل_بروب": "zuko.distributions.Mixture.log_prob",
    "زوكو_ديستريبوتيونس_ميكستور_عينة": "zuko.distributions.Mixture.sample",
    "زوكو_ديستريبوتيونس_ميكستور_يكسباند": "zuko.distributions.Mixture.expand",
    "زوكو_ديستريبوتيونس_مينيموم": "zuko.distributions.Minimum",
    "زوكو_ديستريبوتيونس_مينيموم_سجل_بروب": "zuko.distributions.Minimum.log_prob",
    "زوكو_ديستريبوتيونس_مينيموم_عينة": "zuko.distributions.Minimum.sample",
    "زوكو_ديستريبوتيونس_مينيموم_يكسباند": "zuko.distributions.Minimum.expand",
    "زوكو_ديستريبوتيونس_نورماليزينج_فلو": "zuko.distributions.NormalizingFlow",
    "زوكو_ديستريبوتيونس_نورماليزينج_فلو_رسامبل": "zuko.distributions.NormalizingFlow.rsample",
    "زوكو_ديستريبوتيونس_نورماليزينج_فلو_رسامبل_اند_سجل_بروب": "zuko.distributions.NormalizingFlow.rsample_and_log_prob",
    "زوكو_ديستريبوتيونس_نورماليزينج_فلو_سجل_بروب": "zuko.distributions.NormalizingFlow.log_prob",
    "زوكو_ديستريبوتيونس_نورماليزينج_فلو_يكسباند": "zuko.distributions.NormalizingFlow.expand",
    "زوكو_فلوس_اوتوريجريسيف_MAF": "zuko.flows.autoregressive.MAF",
    "زوكو_فلوس_اوتوريجريسيف_ماسكيد_اوتوريجريسيف_ترانسفورم": "zuko.flows.autoregressive.MaskedAutoregressiveTransform",
    "زوكو_فلوس_اوتوريجريسيف_ماسكيد_اوتوريجريسيف_ترانسفورم_فوروارد": "zuko.flows.autoregressive.MaskedAutoregressiveTransform.forward",
    "زوكو_فلوس_اوتوريجريسيف_ماسكيد_اوتوريجريسيف_ترانسفورم_ميتا": "zuko.flows.autoregressive.MaskedAutoregressiveTransform.meta",
    "زوكو_فلوس_اوتوريجريسيف_ماسكيد_اوتوريجريسيف_ترانسفورم_يكسترا_ريبر": "zuko.flows.autoregressive.MaskedAutoregressiveTransform.extra_repr",
    "زوكو_فلوس_جاوسيانيزاتيون_GF": "zuko.flows.gaussianization.GF",
    "زوكو_فلوس_جاوسيانيزاتيون_يليمينت_ويس_ترانسفورم": "zuko.flows.gaussianization.ElementWiseTransform",
    "زوكو_فلوس_جاوسيانيزاتيون_يليمينت_ويس_ترانسفورم_فوروارد": "zuko.flows.gaussianization.ElementWiseTransform.forward",
    "زوكو_فلوس_جاوسيانيزاتيون_يليمينت_ويس_ترانسفورم_يكسترا_ريبر": "zuko.flows.gaussianization.ElementWiseTransform.extra_repr",
    "زوكو_فلوس_سبلين_NCSF": "zuko.flows.spline.NCSF",
    "زوكو_فلوس_سبلين_NSF": "zuko.flows.spline.NSF",
    "زوكو_فلوس_سبلين_سيركولار_RQS_ترانسفورم": "zuko.flows.spline.CircularRQSTransform",
    "زوكو_فلوس_كاوبلينج_NICE": "zuko.flows.coupling.NICE",
    "زوكو_فلوس_كاوبلينج_جينيرال_كاوبلينج_ترانسفورم": "zuko.flows.coupling.GeneralCouplingTransform",
    "زوكو_فلوس_كاوبلينج_جينيرال_كاوبلينج_ترانسفورم_فوروارد": "zuko.flows.coupling.GeneralCouplingTransform.forward",
    "زوكو_فلوس_كاوبلينج_جينيرال_كاوبلينج_ترانسفورم_ميتا": "zuko.flows.coupling.GeneralCouplingTransform.meta",
    "زوكو_فلوس_كاوبلينج_جينيرال_كاوبلينج_ترانسفورم_يكسترا_ريبر": "zuko.flows.coupling.GeneralCouplingTransform.extra_repr",
    "زوكو_فلوس_كاوبلينج_ريل_NVP": "zuko.flows.coupling.RealNVP",
    "زوكو_فلوس_كثير_حدود_BPF": "zuko.flows.polynomial.BPF",
    "زوكو_فلوس_كثير_حدود_SOSPF": "zuko.flows.polynomial.SOSPF",
    "زوكو_فلوس_كثير_حدود_شيفتيد_SOSP_ترانسفورم": "zuko.flows.polynomial.ShiftedSOSPTransform",
    "زوكو_فلوس_كونتينواوس_CNF": "zuko.flows.continuous.CNF",
    "زوكو_فلوس_كونتينواوس_FFJ_ترانسفورم": "zuko.flows.continuous.FFJTransform",
    "زوكو_فلوس_كونتينواوس_FFJ_ترانسفورم_ف": "zuko.flows.continuous.FFJTransform.f",
    "زوكو_فلوس_كونتينواوس_FFJ_ترانسفورم_فوروارد": "zuko.flows.continuous.FFJTransform.forward",
    "زوكو_فلوس_نيورال_MNN": "zuko.flows.neural.MNN",
    "زوكو_فلوس_نيورال_MNN_ف": "zuko.flows.neural.MNN.f",
    "زوكو_فلوس_نيورال_MNN_فوروارد": "zuko.flows.neural.MNN.forward",
    "زوكو_فلوس_نيورال_NAF": "zuko.flows.neural.NAF",
    "زوكو_فلوس_نيورال_UMNN": "zuko.flows.neural.UMNN",
    "زوكو_فلوس_نيورال_UMNN_ج": "zuko.flows.neural.UMNN.g",
    "زوكو_فلوس_نيورال_UMNN_فوروارد": "zuko.flows.neural.UMNN.forward",
    "زوكو_فلوس_نيورال_UNAF": "zuko.flows.neural.UNAF",
    "زوكو_كسول_فلو": "zuko.lazy.Flow",
    "زوكو_كسول_فلو_فوروارد": "zuko.lazy.Flow.forward",
    "زوكو_كسول_كسول_ترانسفورم": "zuko.lazy.LazyTransform",
    "زوكو_كسول_كسول_ترانسفورم_فوروارد": "zuko.lazy.LazyTransform.forward",
    "زوكو_كسول_كسول_ديستريبوتيون": "zuko.lazy.LazyDistribution",
    "زوكو_كسول_كسول_ديستريبوتيون_فوروارد": "zuko.lazy.LazyDistribution.forward",
    "زوكو_كسول_كسول_كومبوسيد_ترانسفورم": "zuko.lazy.LazyComposedTransform",
    "زوكو_كسول_كسول_كومبوسيد_ترانسفورم_فوروارد": "zuko.lazy.LazyComposedTransform.forward",
    "زوكو_كسول_كسول_ينفيرس": "zuko.lazy.LazyInverse",
    "زوكو_كسول_كسول_ينفيرس_فوروارد": "zuko.lazy.LazyInverse.forward",
    "زوكو_كسول_ونكونديتيونال": "zuko.lazy.Unconditional",
    "زوكو_كسول_ونكونديتيونال_ترانسفورم": "zuko.lazy.UnconditionalTransform",
    "زوكو_كسول_ونكونديتيونال_ترانسفورم_فوروارد": "zuko.lazy.UnconditionalTransform.forward",
    "زوكو_كسول_ونكونديتيونال_ترانسفورم_يكسترا_ريبر": "zuko.lazy.UnconditionalTransform.extra_repr",
    "زوكو_كسول_ونكونديتيونال_ديستريبوتيون": "zuko.lazy.UnconditionalDistribution",
    "زوكو_كسول_ونكونديتيونال_ديستريبوتيون_فوروارد": "zuko.lazy.UnconditionalDistribution.forward",
    "زوكو_كسول_ونكونديتيونال_ديستريبوتيون_يكسترا_ريبر": "zuko.lazy.UnconditionalDistribution.extra_repr",
    "زوكو_كسول_ونكونديتيونال_فوروارد": "zuko.lazy.Unconditional.forward",
    "زوكو_كسول_ونكونديتيونال_يكسترا_ريبر": "zuko.lazy.Unconditional.extra_repr",
    "زوكو_ميكستوريس_GMM": "zuko.mixtures.GMM",
    "زوكو_ميكستوريس_GMM_فوروارد": "zuko.mixtures.GMM.forward",
    "زوكو_ميكستوريس_GMM_ينيتياليز": "zuko.mixtures.GMM.initialize",
    "زوكو_ن_MLP": "zuko.nn.MLP",
    "زوكو_ن_تو_وي_ELU": "zuko.nn.TwoWayELU",
    "زوكو_ن_تو_وي_ELU_فوروارد": "zuko.nn.TwoWayELU.forward",
    "زوكو_ن_ريسيدوال": "zuko.nn.Residual",
    "زوكو_ن_ريسيدوال_فوروارد": "zuko.nn.Residual.forward",
    "زوكو_ن_لير_نورم": "zuko.nn.LayerNorm",
    "زوكو_ن_لير_نورم_فوروارد": "zuko.nn.LayerNorm.forward",
    "زوكو_ن_لينير": "zuko.nn.Linear",
    "زوكو_ن_لينير_2": "zuko.nn.linear",
    "زوكو_ن_لينير_ريسيت_باراميتيرس": "zuko.nn.Linear.reset_parameters",
    "زوكو_ن_لينير_فوروارد": "zuko.nn.Linear.forward",
    "زوكو_ن_لينير_يكسترا_ريبر": "zuko.nn.Linear.extra_repr",
    "زوكو_ن_ماسكيد_MLP": "zuko.nn.MaskedMLP",
    "زوكو_ن_ماسكيد_لينير": "zuko.nn.MaskedLinear",
    "زوكو_ن_ماسكيد_لينير_فوروارد": "zuko.nn.MaskedLinear.forward",
    "زوكو_ن_مونوتونيك_MLP": "zuko.nn.MonotonicMLP",
    "زوكو_ن_مونوتونيك_لينير": "zuko.nn.MonotonicLinear",
    "زوكو_ن_مونوتونيك_لينير_فوروارد": "zuko.nn.MonotonicLinear.forward",
    "زوكو_وتيلس_ادابتيف_تشيكبوينت_ادجوينت": "zuko.utils.AdaptiveCheckpointAdjoint",
    "زوكو_وتيلس_ادابتيف_تشيكبوينت_ادجوينت_باكوارد": "zuko.utils.AdaptiveCheckpointAdjoint.backward",
    "زوكو_وتيلس_ادابتيف_تشيكبوينت_ادجوينت_فوروارد": "zuko.utils.AdaptiveCheckpointAdjoint.forward",
    "زوكو_وتيلس_بارتيال": "zuko.utils.Partial",
    "زوكو_وتيلس_بارتيال_فوروارد": "zuko.utils.Partial.forward",
    "زوكو_وتيلس_بارتيال_يكسترا_ريبر": "zuko.utils.Partial.extra_repr",
    "زوكو_وتيلس_برودكاست": "zuko.utils.broadcast",
    "زوكو_وتيلس_بيسيكتيون": "zuko.utils.Bisection",
    "زوكو_وتيلس_بيسيكتيون_2": "zuko.utils.bisection",
    "زوكو_وتيلس_بيسيكتيون_باكوارد": "zuko.utils.Bisection.backward",
    "زوكو_وتيلس_بيسيكتيون_فوروارد": "zuko.utils.Bisection.forward",
    "زوكو_وتيلس_جاوس_ليجيندر": "zuko.utils.GaussLegendre",
    "زوكو_وتيلس_جاوس_ليجيندر_2": "zuko.utils.gauss_legendre",
    "زوكو_وتيلس_جاوس_ليجيندر_باكوارد": "zuko.utils.GaussLegendre.backward",
    "زوكو_وتيلس_جاوس_ليجيندر_فوروارد": "zuko.utils.GaussLegendre.forward",
    "زوكو_وتيلس_جاوس_ليجيندر_كوادراتور": "zuko.utils.GaussLegendre.quadrature",
    "زوكو_وتيلس_جاوس_ليجيندر_نوديس": "zuko.utils.GaussLegendre.nodes",
    "زوكو_وتيلس_دوبري_45": "zuko.utils.dopri45",
    "زوكو_وتيلس_نيستيد_تينسور": "zuko.utils.NestedTensor",
    "زوكو_وتيلس_ودينت": "zuko.utils.odeint",
    "زوكو_وتيلس_ونباك": "zuko.utils.unpack",
}

ZUKO_CONSTS = {
}

IMPORT_MODULES = ['zuko', 'zuko.bayesian', 'zuko.distributions', 'zuko.flows.autoregressive', 'zuko.flows.continuous', 'zuko.flows.coupling', 'zuko.flows.gaussianization', 'zuko.flows.neural', 'zuko.flows.polynomial', 'zuko.flows.spline', 'zuko.lazy', 'zuko.mixtures', 'zuko.nn', 'zuko.transforms', 'zuko.utils']
IMPORT_CHECK = r"(?<![\w.])(?:zuko)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZUKO_HELP = [
    "# zuko - مكتبة zuko للغة APL",
]

_ZUKO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _zuko_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZUKO_CONSTS:
        return ZUKO_CONSTS[word]
    if word in ZUKO_FUNCS:
        return ZUKO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZUKO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZUKO_TOKEN.sub(_zuko_replace, text)
