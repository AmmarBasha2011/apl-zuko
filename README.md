# مكتبة zuko للغة APL

مكتبة zuko للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `zuko`.

## التثبيت

```
عمار مكتبة تحميل zuko
```

أو من داخل مشروعك:

```apl
استورد zuko
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `zuko`، فلازم تكون متسطبة:

```
pip install zuko
```

## الكلمات اللي بتضيفها

**204 عنصراً عربياً** (الدوال: 204، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `زوكو_بيسيان_بيسيان_موديل` | `zuko.bayesian.BayesianModel` | دالة |
| `زوكو_بيسيان_بيسيان_موديل_ريباراميتيريز` | `zuko.bayesian.BayesianModel.reparameterize` | دالة |
| `زوكو_بيسيان_بيسيان_موديل_عينة_بارامس` | `zuko.bayesian.BayesianModel.sample_params` | دالة |
| `زوكو_بيسيان_بيسيان_موديل_عينة_موديل` | `zuko.bayesian.BayesianModel.sample_model` | دالة |
| `زوكو_بيسيان_بيسيان_موديل_فوروارد` | `zuko.bayesian.BayesianModel.forward` | دالة |
| `زوكو_بيسيان_بيسيان_موديل_كل_ديفيرجينك` | `zuko.bayesian.BayesianModel.kl_divergence` | دالة |
| `زوكو_ترانسفورمس_LU_لينير_ترانسفورم` | `zuko.transforms.LULinearTransform` | دالة |
| `زوكو_ترانسفورمس_LU_لينير_ترانسفورم_سجل_ابس_ديت_جاكوبيان` | `zuko.transforms.LULinearTransform.log_abs_det_jacobian` | دالة |
| `زوكو_ترانسفورمس_SOS_كثير_حدود_ترانسفورم` | `zuko.transforms.SOSPolynomialTransform` | دالة |
| `زوكو_ترانسفورمس_SOS_كثير_حدود_ترانسفورم_ج` | `zuko.transforms.SOSPolynomialTransform.g` | دالة |
| `زوكو_ترانسفورمس_اديتيف_ترانسفورم` | `zuko.transforms.AdditiveTransform` | دالة |
| `زوكو_ترانسفورمس_اديتيف_ترانسفورم_سجل_ابس_ديت_جاكوبيان` | `zuko.transforms.AdditiveTransform.log_abs_det_jacobian` | دالة |
| `زوكو_ترانسفورمس_اوتوريجريسيف_ترانسفورم` | `zuko.transforms.AutoregressiveTransform` | دالة |
| `زوكو_ترانسفورمس_اوتوريجريسيف_ترانسفورم_استدعاء_اند_لادج` | `zuko.transforms.AutoregressiveTransform.call_and_ladj` | دالة |
| `زوكو_ترانسفورمس_اوتوريجريسيف_ترانسفورم_سجل_ابس_ديت_جاكوبيان` | `zuko.transforms.AutoregressiveTransform.log_abs_det_jacobian` | دالة |
| `زوكو_ترانسفورمس_باونديد_بيرنستين_ترانسفورم` | `zuko.transforms.BoundedBernsteinTransform` | دالة |
| `زوكو_ترانسفورمس_بيرموتاتيون_ترانسفورم` | `zuko.transforms.PermutationTransform` | دالة |
| `زوكو_ترانسفورمس_بيرموتاتيون_ترانسفورم_سجل_ابس_ديت_جاكوبيان` | `zuko.transforms.PermutationTransform.log_abs_det_jacobian` | دالة |
| `زوكو_ترانسفورمس_بيرنستين_ترانسفورم` | `zuko.transforms.BernsteinTransform` | دالة |
| `زوكو_ترانسفورمس_بيرنستين_ترانسفورم_ف` | `zuko.transforms.BernsteinTransform.f` | دالة |
| `زوكو_ترانسفورمس_جاوسيانيزاتيون_ترانسفورم` | `zuko.transforms.GaussianizationTransform` | دالة |
| `زوكو_ترانسفورمس_جاوسيانيزاتيون_ترانسفورم_ف` | `zuko.transforms.GaussianizationTransform.f` | دالة |
| `زوكو_ترانسفورمس_ديبيندينت_ترانسفورم` | `zuko.transforms.DependentTransform` | دالة |
| `زوكو_ترانسفورمس_ديبيندينت_ترانسفورم_استدعاء_اند_لادج` | `zuko.transforms.DependentTransform.call_and_ladj` | دالة |
| `زوكو_ترانسفورمس_ديبيندينت_ترانسفورم_سجل_ابس_ديت_جاكوبيان` | `zuko.transforms.DependentTransform.log_abs_det_jacobian` | دالة |
| `زوكو_ترانسفورمس_ديبيندينت_ترانسفورم_فوروارد_شاب` | `zuko.transforms.DependentTransform.forward_shape` | دالة |
| `زوكو_ترانسفورمس_ديبيندينت_ترانسفورم_ينفيرس_شاب` | `zuko.transforms.DependentTransform.inverse_shape` | دالة |
| `زوكو_ترانسفورمس_روتاتيون_ترانسفورم` | `zuko.transforms.RotationTransform` | دالة |
| `زوكو_ترانسفورمس_روتاتيون_ترانسفورم_سجل_ابس_ديت_جاكوبيان` | `zuko.transforms.RotationTransform.log_abs_det_jacobian` | دالة |
| `زوكو_ترانسفورمس_سوفتكليب_ترانسفورم` | `zuko.transforms.SoftclipTransform` | دالة |
| `زوكو_ترانسفورمس_سوفتكليب_ترانسفورم_سجل_ابس_ديت_جاكوبيان` | `zuko.transforms.SoftclipTransform.log_abs_det_jacobian` | دالة |
| `زوكو_ترانسفورمس_سيجنيد_بوير_ترانسفورم` | `zuko.transforms.SignedPowerTransform` | دالة |
| `زوكو_ترانسفورمس_سيجنيد_بوير_ترانسفورم_سجل_ابس_ديت_جاكوبيان` | `zuko.transforms.SignedPowerTransform.log_abs_det_jacobian` | دالة |
| `زوكو_ترانسفورمس_سيركولار_شيفت_ترانسفورم` | `zuko.transforms.CircularShiftTransform` | دالة |
| `زوكو_ترانسفورمس_سيركولار_شيفت_ترانسفورم_سجل_ابس_ديت_جاكوبيان` | `zuko.transforms.CircularShiftTransform.log_abs_det_jacobian` | دالة |
| `زوكو_ترانسفورمس_سين_ترانسفورم` | `zuko.transforms.SinTransform` | دالة |
| `زوكو_ترانسفورمس_سين_ترانسفورم_سجل_ابس_ديت_جاكوبيان` | `zuko.transforms.SinTransform.log_abs_det_jacobian` | دالة |
| `زوكو_ترانسفورمس_فري_فورم_جاكوبيان_ترانسفورم` | `zuko.transforms.FreeFormJacobianTransform` | دالة |
| `زوكو_ترانسفورمس_فري_فورم_جاكوبيان_ترانسفورم_استدعاء_اند_لادج` | `zuko.transforms.FreeFormJacobianTransform.call_and_ladj` | دالة |
| `زوكو_ترانسفورمس_فري_فورم_جاكوبيان_ترانسفورم_سجل_ابس_ديت_جاكوبيان` | `zuko.transforms.FreeFormJacobianTransform.log_abs_det_jacobian` | دالة |
| `زوكو_ترانسفورمس_كاوبلينج_ترانسفورم` | `zuko.transforms.CouplingTransform` | دالة |
| `زوكو_ترانسفورمس_كاوبلينج_ترانسفورم_استدعاء_اند_لادج` | `zuko.transforms.CouplingTransform.call_and_ladj` | دالة |
| `زوكو_ترانسفورمس_كاوبلينج_ترانسفورم_سجل_ابس_ديت_جاكوبيان` | `zuko.transforms.CouplingTransform.log_abs_det_jacobian` | دالة |
| `زوكو_ترانسفورمس_كاوبلينج_ترانسفورم_قسّم` | `zuko.transforms.CouplingTransform.split` | دالة |
| `زوكو_ترانسفورمس_كاوبلينج_ترانسفورم_ميرج` | `zuko.transforms.CouplingTransform.merge` | دالة |
| `زوكو_ترانسفورمس_كوس_ترانسفورم` | `zuko.transforms.CosTransform` | دالة |
| `زوكو_ترانسفورمس_كوس_ترانسفورم_سجل_ابس_ديت_جاكوبيان` | `zuko.transforms.CosTransform.log_abs_det_jacobian` | دالة |
| `زوكو_ترانسفورمس_كومبوسيد_ترانسفورم` | `zuko.transforms.ComposedTransform` | دالة |
| `زوكو_ترانسفورمس_كومبوسيد_ترانسفورم_استدعاء_اند_لادج` | `zuko.transforms.ComposedTransform.call_and_ladj` | دالة |
| `زوكو_ترانسفورمس_كومبوسيد_ترانسفورم_سجل_ابس_ديت_جاكوبيان` | `zuko.transforms.ComposedTransform.log_abs_det_jacobian` | دالة |
| `زوكو_ترانسفورمس_كومبوسيد_ترانسفورم_فوروارد_شاب` | `zuko.transforms.ComposedTransform.forward_shape` | دالة |
| `زوكو_ترانسفورمس_كومبوسيد_ترانسفورم_ينفيرس_شاب` | `zuko.transforms.ComposedTransform.inverse_shape` | دالة |
| `زوكو_ترانسفورمس_مونوتونيك_RQS_ترانسفورم` | `zuko.transforms.MonotonicRQSTransform` | دالة |
| `زوكو_ترانسفورمس_مونوتونيك_RQS_ترانسفورم_استدعاء_اند_لادج` | `zuko.transforms.MonotonicRQSTransform.call_and_ladj` | دالة |
| `زوكو_ترانسفورمس_مونوتونيك_RQS_ترانسفورم_بين` | `zuko.transforms.MonotonicRQSTransform.bin` | دالة |
| `زوكو_ترانسفورمس_مونوتونيك_RQS_ترانسفورم_سجل_ابس_ديت_جاكوبيان` | `zuko.transforms.MonotonicRQSTransform.log_abs_det_jacobian` | دالة |
| `زوكو_ترانسفورمس_مونوتونيك_RQS_ترانسفورم_سيرتشسورتيد` | `zuko.transforms.MonotonicRQSTransform.searchsorted` | دالة |
| `زوكو_ترانسفورمس_مونوتونيك_افين_ترانسفورم` | `zuko.transforms.MonotonicAffineTransform` | دالة |
| `زوكو_ترانسفورمس_مونوتونيك_افين_ترانسفورم_سجل_ابس_ديت_جاكوبيان` | `zuko.transforms.MonotonicAffineTransform.log_abs_det_jacobian` | دالة |
| `زوكو_ترانسفورمس_مونوتونيك_ترانسفورم` | `zuko.transforms.MonotonicTransform` | دالة |
| `زوكو_ترانسفورمس_مونوتونيك_ترانسفورم_استدعاء_اند_لادج` | `zuko.transforms.MonotonicTransform.call_and_ladj` | دالة |
| `زوكو_ترانسفورمس_مونوتونيك_ترانسفورم_سجل_ابس_ديت_جاكوبيان` | `zuko.transforms.MonotonicTransform.log_abs_det_jacobian` | دالة |
| `زوكو_ترانسفورمس_ونكونسترينيد_مونوتونيك_ترانسفورم` | `zuko.transforms.UnconstrainedMonotonicTransform` | دالة |
| `زوكو_ترانسفورمس_ونكونسترينيد_مونوتونيك_ترانسفورم_استدعاء_اند_لادج` | `zuko.transforms.UnconstrainedMonotonicTransform.call_and_ladj` | دالة |
| `زوكو_ترانسفورمس_ونكونسترينيد_مونوتونيك_ترانسفورم_سجل_ابس_ديت_جاكوبيان` | `zuko.transforms.UnconstrainedMonotonicTransform.log_abs_det_jacobian` | دالة |
| `زوكو_ترانسفورمس_ونكونسترينيد_مونوتونيك_ترانسفورم_ف` | `zuko.transforms.UnconstrainedMonotonicTransform.f` | دالة |
| `زوكو_ترانسفورمس_يدينتيتي_ترانسفورم` | `zuko.transforms.IdentityTransform` | دالة |
| `زوكو_ترانسفورمس_يدينتيتي_ترانسفورم_سجل_ابس_ديت_جاكوبيان` | `zuko.transforms.IdentityTransform.log_abs_det_jacobian` | دالة |
| `زوكو_ديستريبوتيونس_بوكس_ونيفورم` | `zuko.distributions.BoxUniform` | دالة |
| `زوكو_ديستريبوتيونس_بوكس_ونيفورم_يكسباند` | `zuko.distributions.BoxUniform.expand` | دالة |
| `زوكو_ديستريبوتيونس_ترانسفورميد_ونيفورم` | `zuko.distributions.TransformedUniform` | دالة |
| `زوكو_ديستريبوتيونس_ترانسفورميد_ونيفورم_يكسباند` | `zuko.distributions.TransformedUniform.expand` | دالة |
| `زوكو_ديستريبوتيونس_ترونكاتيد` | `zuko.distributions.Truncated` | دالة |
| `زوكو_ديستريبوتيونس_ترونكاتيد_رسامبل` | `zuko.distributions.Truncated.rsample` | دالة |
| `زوكو_ديستريبوتيونس_ترونكاتيد_سجل_بروب` | `zuko.distributions.Truncated.log_prob` | دالة |
| `زوكو_ديستريبوتيونس_ترونكاتيد_كدف` | `zuko.distributions.Truncated.cdf` | دالة |
| `زوكو_ديستريبوتيونس_ترونكاتيد_يكسباند` | `zuko.distributions.Truncated.expand` | دالة |
| `زوكو_ديستريبوتيونس_توب_K` | `zuko.distributions.TopK` | دالة |
| `زوكو_ديستريبوتيونس_توب_K_سجل_بروب` | `zuko.distributions.TopK.log_prob` | دالة |
| `زوكو_ديستريبوتيونس_توب_K_عينة` | `zuko.distributions.TopK.sample` | دالة |
| `زوكو_ديستريبوتيونس_توب_K_يكسباند` | `zuko.distributions.TopK.expand` | دالة |
| `زوكو_ديستريبوتيونس_جوينت` | `zuko.distributions.Joint` | دالة |
| `زوكو_ديستريبوتيونس_جوينت_رسامبل` | `zuko.distributions.Joint.rsample` | دالة |
| `زوكو_ديستريبوتيونس_جوينت_سجل_بروب` | `zuko.distributions.Joint.log_prob` | دالة |
| `زوكو_ديستريبوتيونس_جوينت_يكسباند` | `zuko.distributions.Joint.expand` | دالة |
| `زوكو_ديستريبوتيونس_جينيراليزيد_نورمال` | `zuko.distributions.GeneralizedNormal` | دالة |
| `زوكو_ديستريبوتيونس_جينيراليزيد_نورمال_رسامبل` | `zuko.distributions.GeneralizedNormal.rsample` | دالة |
| `زوكو_ديستريبوتيونس_جينيراليزيد_نورمال_سجل_بروب` | `zuko.distributions.GeneralizedNormal.log_prob` | دالة |
| `زوكو_ديستريبوتيونس_جينيراليزيد_نورمال_يكسباند` | `zuko.distributions.GeneralizedNormal.expand` | دالة |
| `زوكو_ديستريبوتيونس_دياج_نورمال` | `zuko.distributions.DiagNormal` | دالة |
| `زوكو_ديستريبوتيونس_دياج_نورمال_يكسباند` | `zuko.distributions.DiagNormal.expand` | دالة |
| `زوكو_ديستريبوتيونس_رتّب` | `zuko.distributions.Sort` | دالة |
| `زوكو_ديستريبوتيونس_رتّب_سجل_بروب` | `zuko.distributions.Sort.log_prob` | دالة |
| `زوكو_ديستريبوتيونس_رتّب_عينة` | `zuko.distributions.Sort.sample` | دالة |
| `زوكو_ديستريبوتيونس_رتّب_يكسباند` | `zuko.distributions.Sort.expand` | دالة |
| `زوكو_ديستريبوتيونس_ماكسيموم` | `zuko.distributions.Maximum` | دالة |
| `زوكو_ديستريبوتيونس_ماكسيموم_يكسباند` | `zuko.distributions.Maximum.expand` | دالة |
| `زوكو_ديستريبوتيونس_ميكستور` | `zuko.distributions.Mixture` | دالة |
| `زوكو_ديستريبوتيونس_ميكستور_سجل_بروب` | `zuko.distributions.Mixture.log_prob` | دالة |
| `زوكو_ديستريبوتيونس_ميكستور_عينة` | `zuko.distributions.Mixture.sample` | دالة |
| `زوكو_ديستريبوتيونس_ميكستور_يكسباند` | `zuko.distributions.Mixture.expand` | دالة |
| `زوكو_ديستريبوتيونس_مينيموم` | `zuko.distributions.Minimum` | دالة |
| `زوكو_ديستريبوتيونس_مينيموم_سجل_بروب` | `zuko.distributions.Minimum.log_prob` | دالة |
| `زوكو_ديستريبوتيونس_مينيموم_عينة` | `zuko.distributions.Minimum.sample` | دالة |
| `زوكو_ديستريبوتيونس_مينيموم_يكسباند` | `zuko.distributions.Minimum.expand` | دالة |
| `زوكو_ديستريبوتيونس_نورماليزينج_فلو` | `zuko.distributions.NormalizingFlow` | دالة |
| `زوكو_ديستريبوتيونس_نورماليزينج_فلو_رسامبل` | `zuko.distributions.NormalizingFlow.rsample` | دالة |
| `زوكو_ديستريبوتيونس_نورماليزينج_فلو_رسامبل_اند_سجل_بروب` | `zuko.distributions.NormalizingFlow.rsample_and_log_prob` | دالة |
| `زوكو_ديستريبوتيونس_نورماليزينج_فلو_سجل_بروب` | `zuko.distributions.NormalizingFlow.log_prob` | دالة |
| `زوكو_ديستريبوتيونس_نورماليزينج_فلو_يكسباند` | `zuko.distributions.NormalizingFlow.expand` | دالة |
| `زوكو_فلوس_اوتوريجريسيف_MAF` | `zuko.flows.autoregressive.MAF` | دالة |
| `زوكو_فلوس_اوتوريجريسيف_ماسكيد_اوتوريجريسيف_ترانسفورم` | `zuko.flows.autoregressive.MaskedAutoregressiveTransform` | دالة |
| `زوكو_فلوس_اوتوريجريسيف_ماسكيد_اوتوريجريسيف_ترانسفورم_فوروارد` | `zuko.flows.autoregressive.MaskedAutoregressiveTransform.forward` | دالة |
| `زوكو_فلوس_اوتوريجريسيف_ماسكيد_اوتوريجريسيف_ترانسفورم_ميتا` | `zuko.flows.autoregressive.MaskedAutoregressiveTransform.meta` | دالة |
| `زوكو_فلوس_اوتوريجريسيف_ماسكيد_اوتوريجريسيف_ترانسفورم_يكسترا_ريبر` | `zuko.flows.autoregressive.MaskedAutoregressiveTransform.extra_repr` | دالة |
| `زوكو_فلوس_جاوسيانيزاتيون_GF` | `zuko.flows.gaussianization.GF` | دالة |
| `زوكو_فلوس_جاوسيانيزاتيون_يليمينت_ويس_ترانسفورم` | `zuko.flows.gaussianization.ElementWiseTransform` | دالة |
| `زوكو_فلوس_جاوسيانيزاتيون_يليمينت_ويس_ترانسفورم_فوروارد` | `zuko.flows.gaussianization.ElementWiseTransform.forward` | دالة |
| `زوكو_فلوس_جاوسيانيزاتيون_يليمينت_ويس_ترانسفورم_يكسترا_ريبر` | `zuko.flows.gaussianization.ElementWiseTransform.extra_repr` | دالة |
| `زوكو_فلوس_سبلين_NCSF` | `zuko.flows.spline.NCSF` | دالة |
| `زوكو_فلوس_سبلين_NSF` | `zuko.flows.spline.NSF` | دالة |
| `زوكو_فلوس_سبلين_سيركولار_RQS_ترانسفورم` | `zuko.flows.spline.CircularRQSTransform` | دالة |
| `زوكو_فلوس_كاوبلينج_NICE` | `zuko.flows.coupling.NICE` | دالة |
| `زوكو_فلوس_كاوبلينج_جينيرال_كاوبلينج_ترانسفورم` | `zuko.flows.coupling.GeneralCouplingTransform` | دالة |
| `زوكو_فلوس_كاوبلينج_جينيرال_كاوبلينج_ترانسفورم_فوروارد` | `zuko.flows.coupling.GeneralCouplingTransform.forward` | دالة |
| `زوكو_فلوس_كاوبلينج_جينيرال_كاوبلينج_ترانسفورم_ميتا` | `zuko.flows.coupling.GeneralCouplingTransform.meta` | دالة |
| `زوكو_فلوس_كاوبلينج_جينيرال_كاوبلينج_ترانسفورم_يكسترا_ريبر` | `zuko.flows.coupling.GeneralCouplingTransform.extra_repr` | دالة |
| `زوكو_فلوس_كاوبلينج_ريل_NVP` | `zuko.flows.coupling.RealNVP` | دالة |
| `زوكو_فلوس_كثير_حدود_BPF` | `zuko.flows.polynomial.BPF` | دالة |
| `زوكو_فلوس_كثير_حدود_SOSPF` | `zuko.flows.polynomial.SOSPF` | دالة |
| `زوكو_فلوس_كثير_حدود_شيفتيد_SOSP_ترانسفورم` | `zuko.flows.polynomial.ShiftedSOSPTransform` | دالة |
| `زوكو_فلوس_كونتينواوس_CNF` | `zuko.flows.continuous.CNF` | دالة |
| `زوكو_فلوس_كونتينواوس_FFJ_ترانسفورم` | `zuko.flows.continuous.FFJTransform` | دالة |
| `زوكو_فلوس_كونتينواوس_FFJ_ترانسفورم_ف` | `zuko.flows.continuous.FFJTransform.f` | دالة |
| `زوكو_فلوس_كونتينواوس_FFJ_ترانسفورم_فوروارد` | `zuko.flows.continuous.FFJTransform.forward` | دالة |
| `زوكو_فلوس_نيورال_MNN` | `zuko.flows.neural.MNN` | دالة |
| `زوكو_فلوس_نيورال_MNN_ف` | `zuko.flows.neural.MNN.f` | دالة |
| `زوكو_فلوس_نيورال_MNN_فوروارد` | `zuko.flows.neural.MNN.forward` | دالة |
| `زوكو_فلوس_نيورال_NAF` | `zuko.flows.neural.NAF` | دالة |
| `زوكو_فلوس_نيورال_UMNN` | `zuko.flows.neural.UMNN` | دالة |
| `زوكو_فلوس_نيورال_UMNN_ج` | `zuko.flows.neural.UMNN.g` | دالة |
| `زوكو_فلوس_نيورال_UMNN_فوروارد` | `zuko.flows.neural.UMNN.forward` | دالة |
| `زوكو_فلوس_نيورال_UNAF` | `zuko.flows.neural.UNAF` | دالة |
| `زوكو_كسول_فلو` | `zuko.lazy.Flow` | دالة |
| `زوكو_كسول_فلو_فوروارد` | `zuko.lazy.Flow.forward` | دالة |
| `زوكو_كسول_كسول_ترانسفورم` | `zuko.lazy.LazyTransform` | دالة |
| `زوكو_كسول_كسول_ترانسفورم_فوروارد` | `zuko.lazy.LazyTransform.forward` | دالة |
| `زوكو_كسول_كسول_ديستريبوتيون` | `zuko.lazy.LazyDistribution` | دالة |
| `زوكو_كسول_كسول_ديستريبوتيون_فوروارد` | `zuko.lazy.LazyDistribution.forward` | دالة |
| `زوكو_كسول_كسول_كومبوسيد_ترانسفورم` | `zuko.lazy.LazyComposedTransform` | دالة |
| `زوكو_كسول_كسول_كومبوسيد_ترانسفورم_فوروارد` | `zuko.lazy.LazyComposedTransform.forward` | دالة |
| `زوكو_كسول_كسول_ينفيرس` | `zuko.lazy.LazyInverse` | دالة |
| `زوكو_كسول_كسول_ينفيرس_فوروارد` | `zuko.lazy.LazyInverse.forward` | دالة |
| `زوكو_كسول_ونكونديتيونال` | `zuko.lazy.Unconditional` | دالة |
| `زوكو_كسول_ونكونديتيونال_ترانسفورم` | `zuko.lazy.UnconditionalTransform` | دالة |
| `زوكو_كسول_ونكونديتيونال_ترانسفورم_فوروارد` | `zuko.lazy.UnconditionalTransform.forward` | دالة |
| `زوكو_كسول_ونكونديتيونال_ترانسفورم_يكسترا_ريبر` | `zuko.lazy.UnconditionalTransform.extra_repr` | دالة |
| `زوكو_كسول_ونكونديتيونال_ديستريبوتيون` | `zuko.lazy.UnconditionalDistribution` | دالة |
| `زوكو_كسول_ونكونديتيونال_ديستريبوتيون_فوروارد` | `zuko.lazy.UnconditionalDistribution.forward` | دالة |
| `زوكو_كسول_ونكونديتيونال_ديستريبوتيون_يكسترا_ريبر` | `zuko.lazy.UnconditionalDistribution.extra_repr` | دالة |
| `زوكو_كسول_ونكونديتيونال_فوروارد` | `zuko.lazy.Unconditional.forward` | دالة |
| `زوكو_كسول_ونكونديتيونال_يكسترا_ريبر` | `zuko.lazy.Unconditional.extra_repr` | دالة |
| `زوكو_ميكستوريس_GMM` | `zuko.mixtures.GMM` | دالة |
| `زوكو_ميكستوريس_GMM_فوروارد` | `zuko.mixtures.GMM.forward` | دالة |
| `زوكو_ميكستوريس_GMM_ينيتياليز` | `zuko.mixtures.GMM.initialize` | دالة |
| `زوكو_ن_MLP` | `zuko.nn.MLP` | دالة |
| `زوكو_ن_تو_وي_ELU` | `zuko.nn.TwoWayELU` | دالة |
| `زوكو_ن_تو_وي_ELU_فوروارد` | `zuko.nn.TwoWayELU.forward` | دالة |
| `زوكو_ن_ريسيدوال` | `zuko.nn.Residual` | دالة |
| `زوكو_ن_ريسيدوال_فوروارد` | `zuko.nn.Residual.forward` | دالة |
| `زوكو_ن_لير_نورم` | `zuko.nn.LayerNorm` | دالة |
| `زوكو_ن_لير_نورم_فوروارد` | `zuko.nn.LayerNorm.forward` | دالة |
| `زوكو_ن_لينير` | `zuko.nn.Linear` | دالة |
| `زوكو_ن_لينير_2` | `zuko.nn.linear` | دالة |
| `زوكو_ن_لينير_ريسيت_باراميتيرس` | `zuko.nn.Linear.reset_parameters` | دالة |
| `زوكو_ن_لينير_فوروارد` | `zuko.nn.Linear.forward` | دالة |
| `زوكو_ن_لينير_يكسترا_ريبر` | `zuko.nn.Linear.extra_repr` | دالة |
| `زوكو_ن_ماسكيد_MLP` | `zuko.nn.MaskedMLP` | دالة |
| `زوكو_ن_ماسكيد_لينير` | `zuko.nn.MaskedLinear` | دالة |
| `زوكو_ن_ماسكيد_لينير_فوروارد` | `zuko.nn.MaskedLinear.forward` | دالة |
| `زوكو_ن_مونوتونيك_MLP` | `zuko.nn.MonotonicMLP` | دالة |
| `زوكو_ن_مونوتونيك_لينير` | `zuko.nn.MonotonicLinear` | دالة |
| `زوكو_ن_مونوتونيك_لينير_فوروارد` | `zuko.nn.MonotonicLinear.forward` | دالة |
| `زوكو_وتيلس_ادابتيف_تشيكبوينت_ادجوينت` | `zuko.utils.AdaptiveCheckpointAdjoint` | دالة |
| `زوكو_وتيلس_ادابتيف_تشيكبوينت_ادجوينت_باكوارد` | `zuko.utils.AdaptiveCheckpointAdjoint.backward` | دالة |
| `زوكو_وتيلس_ادابتيف_تشيكبوينت_ادجوينت_فوروارد` | `zuko.utils.AdaptiveCheckpointAdjoint.forward` | دالة |
| `زوكو_وتيلس_بارتيال` | `zuko.utils.Partial` | دالة |
| `زوكو_وتيلس_بارتيال_فوروارد` | `zuko.utils.Partial.forward` | دالة |
| `زوكو_وتيلس_بارتيال_يكسترا_ريبر` | `zuko.utils.Partial.extra_repr` | دالة |
| `زوكو_وتيلس_برودكاست` | `zuko.utils.broadcast` | دالة |
| `زوكو_وتيلس_بيسيكتيون` | `zuko.utils.Bisection` | دالة |
| `زوكو_وتيلس_بيسيكتيون_2` | `zuko.utils.bisection` | دالة |
| `زوكو_وتيلس_بيسيكتيون_باكوارد` | `zuko.utils.Bisection.backward` | دالة |
| `زوكو_وتيلس_بيسيكتيون_فوروارد` | `zuko.utils.Bisection.forward` | دالة |
| `زوكو_وتيلس_جاوس_ليجيندر` | `zuko.utils.GaussLegendre` | دالة |
| `زوكو_وتيلس_جاوس_ليجيندر_2` | `zuko.utils.gauss_legendre` | دالة |
| `زوكو_وتيلس_جاوس_ليجيندر_باكوارد` | `zuko.utils.GaussLegendre.backward` | دالة |
| `زوكو_وتيلس_جاوس_ليجيندر_فوروارد` | `zuko.utils.GaussLegendre.forward` | دالة |
| `زوكو_وتيلس_جاوس_ليجيندر_كوادراتور` | `zuko.utils.GaussLegendre.quadrature` | دالة |
| `زوكو_وتيلس_جاوس_ليجيندر_نوديس` | `zuko.utils.GaussLegendre.nodes` | دالة |
| `زوكو_وتيلس_دوبري_45` | `zuko.utils.dopri45` | دالة |
| `زوكو_وتيلس_نيستيد_تينسور` | `zuko.utils.NestedTensor` | دالة |
| `زوكو_وتيلس_ودينت` | `zuko.utils.odeint` | دالة |
| `زوكو_وتيلس_ونباك` | `zuko.utils.unpack` | دالة |
