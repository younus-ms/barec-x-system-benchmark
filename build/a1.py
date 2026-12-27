from an import A, S, X, D, C, BX, f, pc
B = S['bench']
PL = B['per_level']
PB = B['per_band']
BW = B['best_worst']
SYS_AR = {'gpt': 'GPT-5.5', 'gemini': 'Gemini-3-Flash', 'rule_based': 'النظام القاعدي'}
SYS_EN = {'gpt': 'GPT-5.5', 'gemini': 'Gemini-3-Flash', 'rule_based': 'rule-based'}
def pl(k, s, m='exact'): return PL[str(k)][s][m]
def pn(k): return PL[str(k)]['n']

A('B01', 'bench', 'دقة أفضل نظام تتغير 75 نقطة بين المستويات', 'The best system swings 75 points across levels',
  [('bench.cross_level.acc_spread_gpt', 'المدى (نقطة)', 'spread (points)', f(B['cross_level']['acc_spread_gpt'])), ('bench.per_level.9.gpt.exact', 'أفضل مستوى (9)', 'best level (9)', f(pl(9, 'gpt'))), ('bench.per_level.11.gpt.exact', 'أسوأ مستوى (11)', 'worst level (11)', f(pl(11, 'gpt')))],
  f"{f(pl(9,'gpt'))}% − {f(pl(11,'gpt'))}% = {pl(9,'gpt') - pl(11,'gpt'):,.2f} نقطة بين المستوى 9 والمستوى 11.",
  f"{f(pl(9,'gpt'))}% − {f(pl(11,'gpt'))}% = {pl(9,'gpt') - pl(11,'gpt'):,.2f} points between level 9 and level 11.",
  'أن الدقة محسوبة لكل مستوى على جمل ذلك المستوى وحدها، وأن التطابق التام يعني تطابق مجموعة الأكواد كاملة.',
  'That accuracy is computed within each level separately and exact match means the full code set matches.',
  f"دقة GPT-5.5 ليست رقمًا واحدًا: {f(pl(9,'gpt'))}% في المستوى 9 و{f(pl(11,'gpt'))}% في المستوى 11. المتوسط 56.4% يخفي مدى {f(B['cross_level']['acc_spread_gpt'])} نقطة، وهذا أهم ما في هذا القسم.",
  f"GPT-5.5's accuracy is not one number: {f(pl(9,'gpt'))}% at level 9 and {f(pl(11,'gpt'))}% at level 11. The 56.4% average hides a {f(B['cross_level']['acc_spread_gpt'])}-point spread, and that is the headline of this section.")

A('B02', 'bench', 'المستوى 11 يهدم GPT-5.5', 'Level 11 breaks GPT-5.5',
  [('bench.per_level.11.gpt.exact', 'تطابق تام (%)', 'exact (%)', f(pl(11,'gpt'))), ('bench.per_level.11.gemini.exact', 'Gemini (%)', 'Gemini (%)', f(pl(11,'gemini'))), ('bench.per_level.11.rule_based.exact', 'القاعدي (%)', 'rule-based (%)', f(pl(11,'rule_based')))],
  f"المستوى 11: GPT {f(pl(11,'gpt'))}%، Gemini {f(pl(11,'gemini'))}%، القاعدي {f(pl(11,'rule_based'))}%، على {f(pn(11))} جملة.",
  f"level 11: GPT {f(pl(11,'gpt'))}%, Gemini {f(pl(11,'gemini'))}%, rule-based {f(pl(11,'rule_based'))}% over {f(pn(11))} sentences.",
  'أن العينة {n} جملة كافية للمقارنة لكنها لا تكفي لاستنتاج عن سبب لغوي محدد.'.format(n=f(pn(11))),
  'That {n} sentences is enough for the comparison but not for a claim about a specific linguistic cause.'.format(n=f(pn(11))),
  f"في المستوى 11 ينخفض GPT إلى {f(pl(11,'gpt'))}% بينما يبقى القاعدي عند {f(pl(11,'rule_based'))}%. هذا انهيار موضعي لنموذج واحد، وليس صعوبة مشتركة في المستوى.",
  f"At level 11 GPT drops to {f(pl(11,'gpt'))}% while the rule system stays at {f(pl(11,'rule_based'))}%. That is a local collapse of one model, not shared difficulty at the level.")

A('B03', 'bench', 'المستوى 13 يهدم النظام القاعدي', 'Level 13 breaks the rule system',
  [('bench.per_level.13.rule_based.exact', 'تطابق تام (%)', 'exact (%)', f(pl(13,'rule_based'))), ('bench.per_level.13.rule_based.category', 'تطابق البُعد (%)', 'category (%)', f(pl(13,'rule_based','category'))), ('bench.per_level.13.gpt.exact', 'GPT (%)', 'GPT (%)', f(pl(13,'gpt')))],
  f"المستوى 13: القاعدي {f(pl(13,'rule_based'))}% تام مقابل {f(pl(13,'rule_based','category'))}% في البُعد؛ وGPT {f(pl(13,'gpt'))}%.",
  f"level 13: rule-based {f(pl(13,'rule_based'))}% exact against {f(pl(13,'rule_based','category'))}% on dimension; GPT {f(pl(13,'gpt'))}%.",
  'أن تطابق البُعد يتجاهل رقم السبب داخل البُعد، فالفارق الكبير يعني اختيار البُعد الصحيح ورقم السبب الخطأ.',
  'That dimension match ignores the reason index inside the dimension, so a big gap means right dimension, wrong reason.',
  f"النظام القاعدي يختار البُعد الصحيح في {f(pl(13,'rule_based','category'))}% ويخطئ رقم السبب فيبقى {f(pl(13,'rule_based'))}% فقط. المستوى 13 هو أسوأ نقطة له على السلم كله.",
  f"The rule system picks the right dimension {f(pl(13,'rule_based','category'))}% of the time and misses the reason index, landing at {f(pl(13,'rule_based'))}%. Level 13 is its worst point on the whole ladder.")

A('B04', 'bench', 'أفضل مستوى لكل نظام', 'Each system\'s best level',
  [('bench.best_worst.gpt.best', 'GPT', 'GPT', f"{BW['gpt']['best'][0]} ({f(BW['gpt']['best'][1])}%)"), ('bench.best_worst.gemini.best', 'Gemini', 'Gemini', f"{BW['gemini']['best'][0]} ({f(BW['gemini']['best'][1])}%)"), ('bench.best_worst.rule_based.best', 'القاعدي', 'rule-based', f"{BW['rule_based']['best'][0]} ({f(BW['rule_based']['best'][1])}%)")],
  f"أفضل مستوى (بعينة 20 جملة أو أكثر): GPT {BW['gpt']['best'][0]} بـ{f(BW['gpt']['best'][1])}%، Gemini {BW['gemini']['best'][0]} بـ{f(BW['gemini']['best'][1])}%، القاعدي {BW['rule_based']['best'][0]} بـ{f(BW['rule_based']['best'][1])}%.",
  f"best level (20+ sentences): GPT {BW['gpt']['best'][0]} at {f(BW['gpt']['best'][1])}%, Gemini {BW['gemini']['best'][0]} at {f(BW['gemini']['best'][1])}%, rule-based {BW['rule_based']['best'][0]} at {f(BW['rule_based']['best'][1])}%.",
  'أننا نستبعد المستويات التي فيها أقل من 20 جملة لتفادي نسب مبنية على ثلاث أو خمس جمل.',
  'That levels with fewer than 20 sentences are excluded to avoid rates built on three or five sentences.',
  f"النظامان اللغويان والقاعدي يتفقون على أن المستويات العليا (16-17) أسهل من المتوسطة، وهو عكس الحدس: المستويات العليا أوضح في أسبابها لأن الدليل يحددها بصرامة.",
  f"Both language models and the rule system find the top levels (16-17) easier than the middle ones, against intuition: high levels have clearer reasons because the guideline pins them down tightly.")

A('B05', 'bench', 'أسوأ مستوى لكل نظام', 'Each system\'s worst level',
  [('bench.best_worst.gpt.worst', 'GPT', 'GPT', f"{BW['gpt']['worst'][0]} ({f(BW['gpt']['worst'][1])}%)"), ('bench.best_worst.gemini.worst', 'Gemini', 'Gemini', f"{BW['gemini']['worst'][0]} ({f(BW['gemini']['worst'][1])}%)"), ('bench.best_worst.rule_based.worst', 'القاعدي', 'rule-based', f"{BW['rule_based']['worst'][0]} ({f(BW['rule_based']['worst'][1])}%)")],
  f"أسوأ مستوى: GPT {BW['gpt']['worst'][0]} بـ{f(BW['gpt']['worst'][1])}%، Gemini {BW['gemini']['worst'][0]} بـ{f(BW['gemini']['worst'][1])}%، القاعدي {BW['rule_based']['worst'][0]} بـ{f(BW['rule_based']['worst'][1])}%.",
  f"worst level: GPT {BW['gpt']['worst'][0]} at {f(BW['gpt']['worst'][1])}%, Gemini {BW['gemini']['worst'][0]} at {f(BW['gemini']['worst'][1])}%, rule-based {BW['rule_based']['worst'][0]} at {f(BW['rule_based']['worst'][1])}%.",
  'أن الأسوأ محسوب على المستويات التي فيها 20 جملة أو أكثر، فالمستويات النادرة مستبعدة.',
  'That the worst is computed over levels with 20+ sentences, so rare levels are excluded.',
  f"كل نظام ينهار في مستوى مختلف: GPT في 11، Gemini في 5، والقاعدي في 13. لا يوجد مستوى واحد يفشل فيه الجميع، وهذا يعني أن الخطأ مرتبط بطريقة كل نظام لا بالمستوى وحده.",
  f"Each system collapses at a different level: GPT at 11, Gemini at 5, the rule system at 13. No single level defeats all three, so the failure follows each system's method rather than the level alone.")

A('B06', 'bench', 'مدى النظام القاعدي 98 نقطة', 'The rule system spans 98 points',
  [('bench.cross_level.acc_spread_rule', 'المدى (نقطة)', 'spread (points)', f(B['cross_level']['acc_spread_rule'])), ('bench.cross_level.acc_spread_gpt', 'مدى GPT', 'GPT spread', f(B['cross_level']['acc_spread_gpt']))],
  f"{f(B['cross_level']['acc_spread_rule'])} نقطة للقاعدي مقابل {f(B['cross_level']['acc_spread_gpt'])} لـGPT.",
  f"{f(B['cross_level']['acc_spread_rule'])} points for the rule system against {f(B['cross_level']['acc_spread_gpt'])} for GPT.",
  'أن المدى هو الفرق بين أعلى دقة وأدنى دقة على مستوى واحد من 19.',
  'That the spread is the gap between the highest and lowest per-level accuracy across the 19 levels.',
  f"القاعدي يتأرجح بين {f(pl(17,'rule_based'))}% في المستوى 17 و{f(pl(13,'rule_based'))}% في 13، أي مدى {f(B['cross_level']['acc_spread_rule'])} نقطة. نظام يعتمد على قواعد صريحة ينجح تمامًا حيث تنطبق القاعدة ويفشل تمامًا حيث لا تنطبق.",
  f"The rule system moves between {f(pl(17,'rule_based'))}% at level 17 and {f(pl(13,'rule_based'))}% at 13, a {f(B['cross_level']['acc_spread_rule'])}-point spread. A rule-based system works perfectly where its rules apply and fails completely where they do not.")

A('B07', 'bench', 'المستوى 12: القاعدي يتقدم', 'Level 12: the rule system leads',
  [('bench.per_level.12.rule_based.exact', 'القاعدي', 'rule-based', f(pl(12,'rule_based'))), ('bench.per_level.12.gpt.exact', 'GPT', 'GPT', f(pl(12,'gpt'))), ('bench.per_level.12.n', 'جمل', 'sentences', f(pn(12)))],
  f"المستوى 12 ({f(pn(12))} جملة): القاعدي {f(pl(12,'rule_based'))}% وGPT {f(pl(12,'gpt'))}%.",
  f"level 12 ({f(pn(12))} sentences): rule-based {f(pl(12,'rule_based'))}%, GPT {f(pl(12,'gpt'))}%.",
  'أن المستوى 12 أكبر مستوى في المجموعة، فنتيجته الأكثر ثباتًا إحصائيًا بين المستويات.',
  'That level 12 is the largest level in the set, making its result the most stable statistically.',
  f"على أكبر مستوى في المجموعة يتقدم القاعدي ({f(pl(12,'rule_based'))}%) على GPT ({f(pl(12,'gpt'))}%) بـ{round(pl(12,'rule_based') - pl(12,'gpt'), 2)} نقطة. على البيانات الأكثر ثقة، القواعد الصريحة تكسب.",
  f"On the largest level the rule system ({f(pl(12,'rule_based'))}%) beats GPT ({f(pl(12,'gpt'))}%) by {round(pl(12,'rule_based') - pl(12,'gpt'), 2)} points. On the most reliable data, explicit rules win.")

A('B08', 'bench', 'المستوى 14: النقيضان', 'Level 14: the two extremes',
  [('bench.per_level.14.gpt.exact', 'GPT تام', 'GPT exact', f(pl(14,'gpt'))), ('bench.per_level.14.rule_based.exact', 'القاعدي تام', 'rule exact', f(pl(14,'rule_based'))), ('bench.per_level.14.rule_based.category', 'القاعدي بُعد', 'rule category', f(pl(14,'rule_based','category')))],
  f"المستوى 14 ({f(pn(14))} جملة): GPT {f(pl(14,'gpt'))}% مقابل القاعدي {f(pl(14,'rule_based'))}%، لكن القاعدي {f(pl(14,'rule_based','category'))}% في تطابق البُعد.",
  f"level 14 ({f(pn(14))} sentences): GPT {f(pl(14,'gpt'))}% against rule-based {f(pl(14,'rule_based'))}%, though the rule system reaches {f(pl(14,'rule_based','category'))}% on dimension.",
  'أن الفارق بين 9.79% و93.77% للقاعدي نفسه يعني أن السبب الخطأ هو رقم داخل البُعد الصحيح.',
  'That the gap between 9.79% and 93.77% inside the rule system means the wrong reason number inside the right dimension.',
  f"على ثاني أكبر مستوى: GPT يصيب {f(pl(14,'gpt'))}% والقاعدي {f(pl(14,'rule_based'))}% فقط، لكنه يصيب البُعد في {f(pl(14,'rule_based','category'))}%. النظام يعرف أين المشكلة ويجهل أي سبب بالتحديد.",
  f"On the second largest level GPT hits {f(pl(14,'gpt'))}% and the rule system only {f(pl(14,'rule_based'))}%, while its dimension match reaches {f(pl(14,'rule_based','category'))}%. It knows where the problem is and not which exact reason.")

A('B09', 'bench', 'المستويات العليا أسهل على الجميع', 'The top levels are easier for everyone',
  [('bench.per_band.b5.gpt.exact', 'GPT في 16-19 (%)', 'GPT at 16-19 (%)', f(PB['b5']['gpt']['exact'])), ('bench.per_band.b3.gpt.exact', 'GPT في 10-12 (%)', 'GPT at 10-12 (%)', f(PB['b3']['gpt']['exact'])), ('bench.per_band.b5.rule_based.category', 'القاعدي بُعد في 16-19 (%)', 'rule category at 16-19 (%)', f(PB['b5']['rule_based']['category']))],
  f"GPT: {f(PB['b5']['gpt']['exact'])}% في 16-19 مقابل {f(PB['b3']['gpt']['exact'])}% في 10-12؛ القاعدي في 16-19: {f(PB['b5']['rule_based']['category'])}% تطابق بُعد.",
  f"GPT: {f(PB['b5']['gpt']['exact'])}% at 16-19 against {f(PB['b3']['gpt']['exact'])}% at 10-12; rule-based at 16-19: {f(PB['b5']['rule_based']['category'])}% dimension match.",
  'أن الكتل الخمس مجمّعة من المستويات المتجاورة، وأن الكتلة 16-19 فيها 78 جملة فقط.',
  'That the five bands group adjacent levels and the 16-19 band holds only 78 sentences.',
  f"الكتلة 16-19 أعلى دقة من 10-12 لكل الأنظمة تقريبًا. السبب المرجح أن دليل المستويات العليا يحصر أسبابًا محددة، فيسهل على النظام أن يصيب؛ وهذا يقلب فكرة أن «الأصعب على القارئ أصعب على النظام».",
  f"The 16-19 band scores higher than 10-12 for nearly every system. The likely reason is that the guideline pins down a narrow set of reasons at high levels, making them easy to hit, which reverses the idea that what is harder for a reader is harder for a system.")

A('B10', 'bench', 'الكتلة 10-12 أضعف نقطة للنماذج', 'The 10-12 band is the weakest for the models',
  [('bench.per_band.b3.gpt.exact', 'GPT', 'GPT', f(PB['b3']['gpt']['exact'])), ('bench.per_band.b3.gemini.exact', 'Gemini', 'Gemini', f(PB['b3']['gemini']['exact'])), ('bench.per_band.b3.n', 'جمل', 'sentences', f(PB['b3']['n']))],
  f"الكتلة 10-12 ({f(PB['b3']['n'])} جملة): GPT {f(PB['b3']['gpt']['exact'])}%، Gemini {f(PB['b3']['gemini']['exact'])}%، القاعدي {f(PB['b3']['rule_based']['exact'])}%.",
  f"band 10-12 ({f(PB['b3']['n'])} sentences): GPT {f(PB['b3']['gpt']['exact'])}%, Gemini {f(PB['b3']['gemini']['exact'])}%, rule-based {f(PB['b3']['rule_based']['exact'])}%.",
  'أن هذه الكتلة هي الأكبر (721 جملة) فأي ضعف فيها يظهر في المتوسط العام بوضوح.',
  'That this is the largest band (721 sentences), so weakness here shows clearly in the overall mean.',
  f"الكتلة 10-12 هي الأكبر والأصعب على النماذج معًا. ولأنها 40% من المجموعة، فإن تحسين الدقة فيها يرفع المتوسط أكثر من أي كتلة أخرى.",
  f"The 10-12 band is the largest and the hardest for both models at once. At 40% of the set, improving it lifts the overall mean more than any other band.")

A('B11', 'bench', 'النموذجان يفشلان في المستويات نفسها', 'The two models fail on the same levels',
  [('bench.cross_level.spearman_gpt_gemini', 'ارتباط الدقة بين GPT وGemini', 'accuracy correlation GPT-Gemini', f(B['cross_level']['spearman_gpt_gemini'])), ('bench.cross_level.spearman_gpt_rule', 'بين GPT والقاعدي', 'GPT-rule correlation', f(B['cross_level']['spearman_gpt_rule']))],
  f"سبيرمان بين دقة GPT ودقة Gemini عبر 19 مستوى = {f(B['cross_level']['spearman_gpt_gemini'])}، وبين GPT والقاعدي = {f(B['cross_level']['spearman_gpt_rule'])}.",
  f"Spearman between GPT and Gemini accuracy across the 19 levels = {f(B['cross_level']['spearman_gpt_gemini'])}, and between GPT and the rule system = {f(B['cross_level']['spearman_gpt_rule'])}.",
  'أن الارتباط هنا بين ملفي دقة (19 نقطة لكل منهما)، لا بين إجابات فردية.',
  'That the correlation is between two accuracy profiles (19 points each), not between individual answers.',
  f"ارتباط {f(B['cross_level']['spearman_gpt_gemini'])} يعني أن النموذجين يتعثران في المستويات نفسها، بينما {f(B['cross_level']['spearman_gpt_rule'])} مع القاعدي يعني أن أخطاءهما لا تترابط. استخدام النظامين معًا قد يعوّض أكثر من استخدام نموذجين لغويين.",
  f"A correlation of {f(B['cross_level']['spearman_gpt_gemini'])} means the two models stumble on the same levels, while {f(B['cross_level']['spearman_gpt_rule'])} with the rule system means their errors are unrelated. Combining a model with the rule system may cover more than combining two models.")

A('B12', 'bench', 'أعلى دقة مطلقة في المجموعة', 'The single highest accuracy in the set',
  [('bench.per_level.9.gpt.exact', 'الدقة', 'accuracy', f(pl(9,'gpt'))), ('bench.per_level.9.n', 'جمل', 'sentences', f(pn(9)))],
  f"{f(pl(9,'gpt'))}% على {f(pn(9))} جملة في المستوى 9.",
  f"{f(pl(9,'gpt'))}% over {f(pn(9))} sentences at level 9.",
  'أن هذه أعلى نقطة في السلم كله وليست متوسطًا، وأن 61 جملة عينة متوسطة.',
  'That this is the highest single point on the ladder, not an average, and 61 sentences is a middling sample.',
  f"أعلى نقطة في المجموعة كلها {f(pl(9,'gpt'))}% عند GPT في المستوى 9. أي أن النظام يبلغ مستوى مقبولًا في نقطة واحدة فقط، ولا يقترب منه في بقية السلم.",
  f"The highest point anywhere is {f(pl(9,'gpt'))}% for GPT at level 9. The system reaches a workable score at one point only and comes nowhere near it elsewhere.")

A('B13', 'bench', 'دقة المستوى 17 عند القاعدي', 'Rule-system accuracy at level 17',
  [('bench.per_level.17.rule_based.exact', 'القاعدي', 'rule-based', f(pl(17,'rule_based'))), ('bench.per_level.17.gpt.exact', 'GPT', 'GPT', f(pl(17,'gpt'))), ('bench.per_level.17.n', 'جمل', 'sentences', f(pn(17)))],
  f"المستوى 17 ({f(pn(17))} جملة): القاعدي {f(pl(17,'rule_based'))}% وGPT {f(pl(17,'gpt'))}%.",
  f"level 17 ({f(pn(17))} sentences): rule-based {f(pl(17,'rule_based'))}%, GPT {f(pl(17,'gpt'))}%.",
  'أن 23 جملة عينة صغيرة، فنقرأ النتيجة كإشارة لا كحكم نهائي.',
  'That 23 sentences is a small sample, so the result is read as a signal, not a verdict.',
  f"عند المستوى 17 يتساوى النظامان عند {f(pl(17,'rule_based'))}%. اتفاقهما هنا لا يعني صحة مطلقة بل أن أسباب هذا المستوى محددة بما يكفي ليصيبها نظامان مختلفان.",
  f"At level 17 both systems sit at {f(pl(17,'rule_based'))}%. Agreement here does not mean absolute truth, only that this level's reasons are specific enough for two different systems to hit.")

A('B14', 'bench', 'أين تتقارب الأنظمة الثلاثة', 'Where all three systems converge',
  [('bench.per_level.17.gpt.exact', 'GPT', 'GPT', f(pl(17,'gpt'))), ('bench.per_level.17.gemini.exact', 'Gemini', 'Gemini', f(pl(17,'gemini'))), ('bench.per_level.17.rule_based.exact', 'القاعدي', 'rule-based', f(pl(17,'rule_based')))],
  f"المستوى 17: {f(pl(17,'gpt'))}% و{f(pl(17,'gemini'))}% و{f(pl(17,'rule_based'))}%.",
  f"level 17: {f(pl(17,'gpt'))}%, {f(pl(17,'gemini'))}%, {f(pl(17,'rule_based'))}%.",
  'أن التقارب محسوب على 23 جملة فقط، والصدفة فيها أرحب.',
  'That convergence rests on 23 sentences only, where chance is more generous.',
  f"الأنظمة الثلاثة تلتقي عند {f(pl(17,'gpt'))}% في المستوى 17. هذا أقرب ما في البيانات إلى «حقيقة متفق عليها»، ويصلح كعينة لاختبار أي نظام جديد قبل تعميمه.",
  f"All three meet at {f(pl(17,'gpt'))}% at level 17. That is the closest thing in the data to an agreed truth, and a useful sample for testing a new system before scaling it.")

A('B15', 'bench', 'المستوى 10: فجوة بين التام والبُعد', 'Level 10: a wide gap between exact and dimension',
  [('bench.per_level.10.gpt.exact', 'تام (%)', 'exact (%)', f(pl(10,'gpt'))), ('bench.per_level.10.gpt.category', 'بُعد (%)', 'category (%)', f(pl(10,'gpt','category'))), ('bench.per_level.10.n', 'جمل', 'sentences', f(pn(10)))],
  f"المستوى 10 ({f(pn(10))} جملة): {f(pl(10,'gpt','category'))}% − {f(pl(10,'gpt'))}% = {pl(10,'gpt','category') - pl(10,'gpt'):,.2f} نقطة.",
  f"level 10 ({f(pn(10))} sentences): {f(pl(10,'gpt','category'))}% − {f(pl(10,'gpt'))}% = {pl(10,'gpt','category') - pl(10,'gpt'):,.2f} points.",
  'أن الفجوة تعني أن البُعد أصيب ورقم السبب أخطئ، وهو نمط متكرر في هذا القسم.',
  'That the gap means the dimension was right and the reason index wrong, a recurring pattern in this section.',
  f"في المستوى 10 يصيب GPT البُعد في {f(pl(10,'gpt','category'))}% ويصيب السبب المحدد في {f(pl(10,'gpt'))}% فقط. الفجوة {round(pl(10,'gpt','category') - pl(10,'gpt'), 2)} نقطة هي المسافة بين «أين» و«أي».",
  f"At level 10 GPT gets the dimension {f(pl(10,'gpt','category'))}% of the time and the specific reason only {f(pl(10,'gpt'))}%. The {round(pl(10,'gpt','category') - pl(10,'gpt'), 2)}-point gap is the distance between \"where\" and \"which\".")

A('B16', 'bench', 'استرجاع أسباب الذهب عند GPT', 'GPT recall of the gold reasons',
  [('bench.per_level.12.gpt.recall', 'استرجاع في 12 (%)', 'recall at 12 (%)', f(pl(12,'gpt','recall'))), ('bench.per_level.14.gpt.recall', 'في 14 (%)', 'at 14 (%)', f(pl(14,'gpt','recall'))), ('bench.per_level.11.gpt.recall', 'في 11 (%)', 'at 11 (%)', f(pl(11,'gpt','recall')))],
  f"الاسترجاع: {f(pl(12,'gpt','recall'))}% في 12، {f(pl(14,'gpt','recall'))}% في 14، {f(pl(11,'gpt','recall'))}% في 11.",
  f"recall: {f(pl(12,'gpt','recall'))}% at 12, {f(pl(14,'gpt','recall'))}% at 14, {f(pl(11,'gpt','recall'))}% at 11.",
  'أن الاسترجاع = تقاطع الأكواد ÷ أكواد الذهب، فالجملة بلا أكواد ذهبية تُحسب استرجاعًا كاملًا.',
  'That recall = intersection ÷ gold codes, so a sentence with no gold codes counts as full recall.',
  f"GPT يسترجع {f(pl(14,'gpt','recall'))}% من أسباب المستوى 14 و{f(pl(11,'gpt','recall'))}% من أسباب 11. الاسترجاع يفسر لماذا يرتفع التطابق التام في 14: الأسباب هناك أقل تنوعًا وأسهل في التسمية.",
  f"GPT recalls {f(pl(14,'gpt','recall'))}% of level-14 reasons and {f(pl(11,'gpt','recall'))}% at level 11. Recall explains the high exact match at 14: reasons there are less varied and easier to name.")

A('B17', 'bench', 'عدد الأسباب التي ينتجها كل نظام', 'How many reasons each system emits',
  [('bench.per_level.12.gpt.labels_mean', 'GPT في 12', 'GPT at 12', f(pl(12,'gpt','labels_mean'))), ('bench.per_level.12.gemini.labels_mean', 'Gemini في 12', 'Gemini at 12', f(pl(12,'gemini','labels_mean'))), ('bench.per_level.12.rule_based.labels_mean', 'القاعدي في 12', 'rule at 12', f(pl(12,'rule_based','labels_mean')))],
  f"المستوى 12: GPT {f(pl(12,'gpt','labels_mean'))} سببًا للجملة، Gemini {f(pl(12,'gemini','labels_mean'))}، القاعدي {f(pl(12,'rule_based','labels_mean'))}؛ والذهب {f(X['labels_mean'])}.",
  f"level 12: GPT {f(pl(12,'gpt','labels_mean'))} reasons per sentence, Gemini {f(pl(12,'gemini','labels_mean'))}, rule {f(pl(12,'rule_based','labels_mean'))}; gold {f(X['labels_mean'])}.",
  'أن المتوسط محسوب على جمل المستوى 12 فقط، وأن الجملة قد تحمل أكثر من سبب.',
  'That the mean is computed on level-12 sentences only and a sentence may carry more than one reason.',
  f"في المستوى 12 ينتج Gemini أسبابًا أكثر ({f(pl(12,'gemini','labels_mean'))}) من GPT ({f(pl(12,'gpt','labels_mean'))}) رغم أن دقته التامة أقل. الإنتاج الأكثر يزيد فرصة إصابة سبب ويزيد خطر إضافة سبب زائد.",
  f"At level 12 Gemini emits more reasons ({f(pl(12,'gemini','labels_mean'))}) than GPT ({f(pl(12,'gpt','labels_mean'))}) while its exact match is lower. Producing more raises the chance of one hit and the risk of one extra.")

A('B18', 'bench', 'المستويات الصغيرة لا تُحكم', 'The small levels cannot be judged',
  [('bench.per_level.1.n', 'جمل المستوى 1', 'sentences at level 1', f(pn(1))), ('bench.per_level.19.n', 'جمل المستوى 19', 'sentences at level 19', f(pn(19))), ('bench.per_level.1.gpt.exact', 'دقة GPT في 1 (%)', 'GPT at level 1 (%)', f(pl(1,'gpt')))],
  f"المستوى 1 فيه {f(pn(1))} جمل والمستوى 19 فيه {f(pn(19))}؛ دقة GPT في المستوى 1 = {f(pl(1,'gpt'))}% أي جملتان من أربع.",
  f"level 1 holds {f(pn(1))} sentences and level 19 holds {f(pn(19))}; GPT at level 1 = {f(pl(1,'gpt'))}%, two sentences out of four.",
  'أن أي نسبة على أربع جمل تتغير 25 نقطة بتغير جملة واحدة.',
  'That any rate over four sentences moves 25 points with a single sentence.',
  f"المستويات 1-2 و18-19 تحمل {f(pn(1) + pn(2) + pn(18) + pn(19))} جملة. نعرض دقتها للأمانة فقط ولا نبني عليها أي حكم، وهذا هو الفرق بين رقم صحيح واستنتاج صحيح.",
  f"Levels 1-2 and 18-19 hold {f(pn(1) + pn(2) + pn(18) + pn(19))} sentences. Their accuracy is shown for completeness only and nothing is concluded from it, the difference between a correct number and a correct conclusion.")
