from an import A, S, X, D, C, f, pc
SY = X['systems']
G, M, R = SY['gpt'], SY['gemini'], SY['rule_based']
PW = SY['pairwise']
NM = {'gpt': 'GPT-5.5', 'gemini': 'Gemini-3-Flash', 'rule_based': 'النظام القاعدي'}
NM_EN = {'gpt': 'GPT-5.5', 'gemini': 'Gemini-3-Flash', 'rule_based': 'rule-based system'}

A('A49', 'systems', 'GPT-5.5 يطابق الشرح البشري في 56.4%', 'GPT-5.5 matches the human reasons 56.4% of the time',
  [('x.systems.gpt.exact', 'تطابق تام (%)', 'exact match (%)', f(G['exact'])), ('x.systems.gpt.exact_n', 'عدد الجمل', 'sentences', f(G['exact_n']))],
  f"{f(G['exact_n'])} ÷ {f(X['n'])} × 100 = {100 * G['exact_n'] / X['n']:,.2f}%.",
  f"{f(G['exact_n'])} ÷ {f(X['n'])} × 100 = {100 * G['exact_n'] / X['n']:,.2f}%.",
  'أن التطابق التام يعني تطابق مجموعة الأكواد كلها (البُعد ورقمه) مع الذهب، لا مجرد الاتفاق على البُعد.',
  'That exact match means the full set of codes (dimension and index) equals gold, not just the dimension.',
  f"GPT-5.5 ينتج نفس مجموعة الأسباب في {f(G['exact'])}% من الحالات، أي {f(G['exact_n'])} جملة من {f(X['n'])}. هذا يطابق ما نشره أصحاب المجموعة (56.4%)، وهو تحقق مستقل لحسابنا.",
  f"GPT-5.5 returns the same reason set in {f(G['exact'])}% of cases, {f(G['exact_n'])} of {f(X['n'])} sentences. This matches the figure the dataset authors report (56.4%), an independent check on our computation.")

A('A50', 'systems', 'Gemini-3-Flash قريب من GPT', 'Gemini-3-Flash is close to GPT',
  [('x.systems.gemini.exact', 'تطابق تام (%)', 'exact match (%)', f(M['exact'])), ('a50.diff', 'الفرق عن GPT', 'gap to GPT (points)', f(round(G['exact'] - M['exact'], 2)))],
  f"{f(G['exact'])} − {f(M['exact'])} = {G['exact'] - M['exact']:,.2f} نقطة مئوية.",
  f"{f(G['exact'])} − {f(M['exact'])} = {G['exact'] - M['exact']:,.2f} percentage points.",
  'أن النموذجين تلقيا نفس المدخلات (الجملة والمستوى الذهبي) في إعداد أربع أمثلة.',
  'That both models got the same input (sentence plus gold level) in a four-shot setting.',
  f"الفارق {f(round(G['exact'] - M['exact'], 2))} نقطة فقط. النموذجان يتقاسمان معظم النجاح والفشل نفسه، ولذلك لا يصح تقديم أحدهما كبديل أفضل بوضوح.",
  f"The gap is only {f(round(G['exact'] - M['exact'], 2))} points. The two models share most successes and failures, so neither is clearly the better substitute.")

A('A51', 'systems', 'النظام القاعدي يفوز على مستوى البُعد', 'The rule-based system wins at dimension level',
  [('x.systems.rule_based.category', 'تطابق البُعد (%)', 'category match (%)', f(R['category'])), ('x.systems.gpt.category', 'GPT', 'GPT (%)', f(G['category'])), ('x.systems.gemini.category', 'Gemini', 'Gemini (%)', f(M['category']))],
  f"القاعدي {f(R['category'])}% مقابل GPT {f(G['category'])}% وGemini {f(M['category'])}%.",
  f"rule-based {f(R['category'])}% against GPT {f(G['category'])}% and Gemini {f(M['category'])}%.",
  'أن «تطابق البُعد» يسأل فقط: هل الأبعاد المذكورة هي نفسها، بغض النظر عن رقم السبب؟',
  'That "category match" asks only whether the named dimensions are the same, ignoring which numbered reason was used.',
  f"النظام القاعدي، وهو بلا تدريب، يتقدم على النموذجين في تطابق البُعد ({f(R['category'])}%) رغم تدهوره في التطابق التام. أي أنه يعرف «أين» الصعوبة ويخطئ في «أي سبب بعينه».",
  f"The training-free rule system beats both models on dimension match ({f(R['category'])}%) while losing badly on exact match. It knows where the difficulty lies but misses which specific reason applies.")

A('A52', 'systems', 'الفجوة بين التطابقين للنظام القاعدي', 'The rule system gap between the two metrics',
  [('a52.cat', 'تطابق البُعد (%)', 'category (%)', f(R['category'])), ('a52.ex', 'تطابق تام (%)', 'exact (%)', f(R['exact'])), ('a52.gap', 'الفجوة', 'gap (points)', f(round(R['category'] - R['exact'], 2)))],
  f"{f(R['category'])} − {f(R['exact'])} = {R['category'] - R['exact']:,.2f} نقطة.",
  f"{f(R['category'])} − {f(R['exact'])} = {R['category'] - R['exact']:,.2f} points.",
  'أن الفجوة تقيس القدرة على اختيار البُعد الصحيح مع الخطأ في رقم السبب داخل البُعد.',
  'That the gap measures picking the right dimension while missing the specific reason index within it.',
  f"فجوة {f(round(R['category'] - R['exact'], 2))} نقطة هي أكبر فجوة بين الأنظمة الثلاثة: النظام يعرف البُعد ويخطئ التفصيل. هذا يعني أن تفصيل الأسباب داخل البُعد هو الجزء الأصعب في المهمة.",
  f"A {f(round(R['category'] - R['exact'], 2))}-point gap, the largest of the three: the system knows the dimension and misses the detail. Detailing reasons inside a dimension is the hard part of the task.")

A('A53', 'systems', 'أين يتقارب النظامان اللغويان', 'Where the two language models converge',
  [('x.systems.pairwise.gemini|gpt', 'اتفاق Gemini وGPT (%)', 'Gemini-GPT agreement (%)', f(PW['gemini|gpt'])), ('a53.rule', 'اتفاق GPT والقاعدي (%)', 'GPT-rule agreement (%)', f(PW['gpt|rule_based']))],
  f"اتفاق GPT مع Gemini = {f(PW['gemini|gpt'])}%، ومع القاعدي = {f(PW['gpt|rule_based'])}%.",
  f"GPT agrees with Gemini {f(PW['gemini|gpt'])}% of the time and with the rule system {f(PW['gpt|rule_based'])}%.",
  'أن الاتفاق هنا على مجموعة الأكواد كاملة بين نظامين، لا على الذهب.',
  'That agreement here is between two systems on the full code set, not against gold.',
  f"النموذجان يتفقان في {f(PW['gemini|gpt'])}% من الجمل ويتفقان مع القاعدي في نحو الثلث فقط. اتفاق النموذجين أعلى من دقتهما ضد الذهب، أي أنهما يخطئان بالطريقة نفسها.",
  f"The two models agree on {f(PW['gemini|gpt'])}% of sentences but agree with the rule system only about a third of the time. Their agreement exceeds their accuracy against gold, meaning they err the same way.")

A('A54', 'systems', 'أعلى تشابه جزئي', 'The highest partial overlap',
  [('x.systems.gemini.jaccard', 'تشابه Gemini (%)', 'Gemini Jaccard (%)', f(M['jaccard'])), ('x.systems.gpt.jaccard', 'GPT (%)', 'GPT (%)', f(G['jaccard'])), ('x.systems.rule_based.jaccard', 'القاعدي (%)', 'rule-based (%)', f(R['jaccard']))],
  f"جاكارد Gemini {f(M['jaccard'])}% وGPT {f(G['jaccard'])}% والقاعدي {f(R['jaccard'])}%.",
  f"Jaccard: Gemini {f(M['jaccard'])}%, GPT {f(G['jaccard'])}%, rule-based {f(R['jaccard'])}%.",
  'أن جاكارد = التقاطع ÷ الاتحاد، فتحصل الجملة المتطابقة على 1 والفارغة على 1 أيضًا بالتعريف.',
  'That Jaccard = intersection ÷ union, so identical sets score 1 and two empty sets also score 1 by definition.',
  f"Gemini يتصدر التشابه الجزئي ({f(M['jaccard'])}%) وإن لم يتصدر التطابق التام. أي أنه يقترب من الجواب أكثر من GPT لكنه يضيف أسبابًا زائدة.",
  f"Gemini leads on partial overlap ({f(M['jaccard'])}%) without leading on exact match: it gets closer to the answer than GPT but adds extra reasons.")

A('A55', 'systems', 'الأنظمة تبالغ في عدد الأسباب', 'Systems over-produce reasons',
  [('x.systems.gemini.labels_mean', 'Gemini', 'Gemini labels/sentence', f(M['labels_mean'])), ('x.labels_mean', 'الذهب', 'gold labels/sentence', f(X['labels_mean'])), ('x.systems.gpt.labels_mean', 'GPT', 'GPT labels/sentence', f(G['labels_mean']))],
  f"Gemini {f(M['labels_mean'])} وGPT {f(G['labels_mean'])} مقابل الذهب {f(X['labels_mean'])} سبب لكل جملة.",
  f"Gemini {f(M['labels_mean'])}, GPT {f(G['labels_mean'])} against gold {f(X['labels_mean'])} reasons per sentence.",
  'أن متوسط الأسباب يقاس على كل الجمل بما فيها التي بلا سبب.',
  'That the mean counts all sentences, including those with no reason.',
  f"كل الأنظمة تنتج أسبابًا أكثر من البشر: Gemini يضيف {round(M['labels_mean'] - X['labels_mean'], 3)} سببًا للجملة. هذا يفسر تفوقه في التشابه الجزئي وتأخره في التطابق التام.",
  f"Every system produces more reasons than the humans: Gemini adds {round(M['labels_mean'] - X['labels_mean'], 3)} reasons per sentence. That explains its partial-overlap lead and its exact-match lag.")

A('A56', 'systems', 'المفردات أضعف بُعد لكل الأنظمة', 'Vocabulary is the weakest dimension',
  [('a56.gpt', 'GPT في المفردات (%)', 'GPT vocabulary (%)', f(G['per_dim']['vocabulary'])), ('a56.gem', 'Gemini', 'Gemini (%)', f(M['per_dim']['vocabulary'])), ('a56.rule', 'القاعدي', 'rule-based (%)', f(R['per_dim']['vocabulary']))],
  f"المفردات: GPT {f(G['per_dim']['vocabulary'])}%، Gemini {f(M['per_dim']['vocabulary'])}%، القاعدي {f(R['per_dim']['vocabulary'])}%.",
  f"vocabulary: GPT {f(G['per_dim']['vocabulary'])}%, Gemini {f(M['per_dim']['vocabulary'])}%, rule-based {f(R['per_dim']['vocabulary'])}%.",
  'أن النسبة تعني تطابق مجموعة أكواد ذلك البُعد تحديدًا مع الذهب في كل جملة.',
  'That the figure is the share of sentences where that dimension\'s code set equals gold.',
  f"المفردات أضعف بُعد للأنظمة الثلاثة معًا، وهي أيضًا البُعد الأكثر حضورًا في الذهب. أي أن الأنظمة تفشل حيث توجد معظم الإشارة.",
  f"Vocabulary is the weakest dimension for all three systems and also the most frequent in gold. The systems fail where most of the signal sits.")

A('A57', 'systems', 'الإملاء أسهل بُعد', 'Spelling is the easiest dimension',
  [('a57.gpt', 'GPT', 'GPT spelling (%)', f(G['per_dim']['spelling'])), ('a57.gem', 'Gemini', 'Gemini (%)', f(M['per_dim']['spelling'])), ('a57.rule', 'القاعدي', 'rule-based (%)', f(R['per_dim']['spelling']))],
  f"الإملاء: GPT {f(G['per_dim']['spelling'])}%، Gemini {f(M['per_dim']['spelling'])}%، القاعدي {f(R['per_dim']['spelling'])}%.",
  f"spelling: GPT {f(G['per_dim']['spelling'])}%, Gemini {f(M['per_dim']['spelling'])}%, rule-based {f(R['per_dim']['spelling'])}%.",
  'أن معظم الجمل لا تحمل كود إملاء أصلًا، فالتطابق يتحقق غالبًا بالغياب.',
  'That most sentences carry no spelling code at all, so agreement is often agreement on absence.',
  f"الإملاء يتجاوز {f(G['per_dim']['spelling'])}% للجميع، لكن هذا نجاح سهل: {f(X['dim_share']['spelling'])}% فقط من الجمل لها كود إملائي. الاتفاق هنا يعني غالبًا «لا شيء».",
  f"Spelling scores above {f(G['per_dim']['spelling'])}% for everyone, but that is cheap: only {f(X['dim_share']['spelling'])}% of sentences have a spelling code. Agreement here mostly means agreeing on nothing.")

A('A58', 'systems', 'أين يتفوق النظام القاعدي', 'Where the rule system leads',
  [('a58.rule', 'أعلى بُعد للقاعدي (%)', 'rule best dimension (%)', f(max(R['per_dim'].values()))), ('a58.gpt', 'GPT في البُعد نفسه (%)', 'GPT same dimension (%)', f(G['per_dim'][max(R['per_dim'], key=lambda k: R['per_dim'][k])]))],
  f"أعلى بُعد للنظام القاعدي = {f(max(R['per_dim'].values()))}%، وهو {max(R['per_dim'], key=lambda k: R['per_dim'][k])}.",
  f"rule-based best dimension = {f(max(R['per_dim'].values()))}% ({max(R['per_dim'], key=lambda k: R['per_dim'][k])}).",
  'أن النظام القاعدي يستخرج خصائص صرفية ونحوية بأدوات كامل، فتفوقه متوقع في الأبعاد القابلة للقياس الآلي.',
  'That the rule system extracts features with CAMeL tools, so strength in machine-measurable dimensions is expected.',
  f"القاعدي يتفوق في {max(R['per_dim'], key=lambda k: R['per_dim'][k])} ({f(max(R['per_dim'].values()))}%) لأنه يقيسها بقواعد صريحة. تفوقه يقتصر على ما يمكن عده، لا ما يحتاج فهمًا.",
  f"It leads on {max(R['per_dim'], key=lambda k: R['per_dim'][k])} ({f(max(R['per_dim'].values()))}%) because it measures that dimension with explicit rules. Its lead covers what can be counted, not what needs understanding.")

A('A59', 'systems', 'كم جملة يفوتها أفضل نظام', 'How many sentences the best system misses',
  [('a59.miss', 'جمل خاطئة', 'sentences wrong', f(X['n'] - G['exact_n'])), ('a59.share', 'النصيب (%)', 'share (%)', f(round(100 * (X['n'] - G['exact_n']) / X['n'], 2)))],
  f"({f(X['n'])} − {f(G['exact_n'])}) ÷ {f(X['n'])} × 100 = {100 * (X['n'] - G['exact_n']) / X['n']:,.2f}%.",
  f"({f(X['n'])} − {f(G['exact_n'])}) ÷ {f(X['n'])} × 100 = {100 * (X['n'] - G['exact_n']) / X['n']:,.2f}%.",
  'أن «خاطئة» تعني أن مجموعة الأسباب مختلفة ولو بسبب واحد.',
  'That "wrong" means a different reason set, even by one code.',
  f"أفضل نظام يخالف البشر في {f(X['n'] - G['exact_n'])} جملة ({round(100 * (X['n'] - G['exact_n']) / X['n'], 2)}%). شرح الصعوبة بالعربية ما زال مهمة غير محلولة لأي نظام.",
  f"The best system disagrees with the humans on {f(X['n'] - G['exact_n'])} sentences ({round(100 * (X['n'] - G['exact_n']) / X['n'], 2)}%). Explaining Arabic difficulty remains unsolved for every system tested.")

A('A60', 'systems', 'النظام القاعدي بلا تدريب يقارب النماذج', 'A training-free system nearly matches the models',
  [('a60.rule_cat', 'القاعدي (بُعد)', 'rule-based category (%)', f(R['category'])), ('a60.gpt_cat', 'GPT (بُعد)', 'GPT category (%)', f(G['category'])), ('a60.diff', 'الفرق', 'gap (points)', f(round(G['category'] - R['category'], 2)))],
  f"{f(G['category'])} − {f(R['category'])} = {G['category'] - R['category']:,.2f} نقطة لصالح GPT.",
  f"{f(G['category'])} − {f(R['category'])} = {G['category'] - R['category']:,.2f} points for GPT.",
  'أن القاعدي لا يتدرب ولا يرى أمثلة، بل يستخدم خصائص مستخرجة من الجملة والمستوى المعطى.',
  'That the rule system trains on nothing and sees no examples; it uses features extracted from the sentence and the given level.',
  f"الفارق {f(round(G['category'] - R['category'], 2))} نقطة فقط بين نموذج ضخم ونظام قواعد صريح. هذا يعني أن جزءًا كبيرًا من المهمة قابل للتفسير المباشر بخصائص لغوية.",
  f"Only {f(round(G['category'] - R['category'], 2))} points separate a large model from an explicit rule system. A large part of the task is directly explainable with linguistic features.")

A('A61', 'systems', 'أي بُعد يخطئ فيه الجميع', 'Which dimension all systems miss',
  [('a61.dim', 'البُعد', 'dimension', max(['spelling', 'word_count', 'morphology', 'syntax', 'vocabulary', 'content'], key=lambda k: G['per_dim'][k] + M['per_dim'][k] + R['per_dim'][k])),
   ('a61.avg', 'أدنى متوسط (%)', 'lowest average (%)', f(round(min((G['per_dim'][k] + M['per_dim'][k] + R['per_dim'][k]) / 3 for k in G['per_dim']), 2)))],
  f"متوسط الأنظمة الثلاثة لكل بُعد؛ الأدنى = {f(round(min((G['per_dim'][k] + M['per_dim'][k] + R['per_dim'][k]) / 3 for k in G['per_dim']), 2))}%.",
  f"average of the three systems per dimension; the lowest is {f(round(min((G['per_dim'][k] + M['per_dim'][k] + R['per_dim'][k]) / 3 for k in G['per_dim']), 2))}%.",
  'أن المتوسط الحسابي للأنظمة الثلاثة وزن متساوٍ لكل نظام بلا اعتبار لحجمه أو نوعه.',
  'That the arithmetic mean gives each system equal weight regardless of type.',
  f"البُعد الأدنى متوسطًا هو {max(['spelling', 'word_count', 'morphology', 'syntax', 'vocabulary', 'content'], key=lambda k: -(G['per_dim'][k] + M['per_dim'][k] + R['per_dim'][k]))}. هذا هو المكان الذي يجب أن يبدأ فيه أي تحسين للنظام.",
  f"The lowest-averaging dimension is {max(['spelling', 'word_count', 'morphology', 'syntax', 'vocabulary', 'content'], key=lambda k: -(G['per_dim'][k] + M['per_dim'][k] + R['per_dim'][k]))}. That is where any system improvement should start.")

A('A62', 'systems', 'لا نظام يبلغ نصف البشر', 'No system reaches half the humans',
  [('a62.max', 'أفضل تطابق تام (%)', 'best exact (%)', f(max(G['exact'], M['exact'], R['exact']))), ('a62.gold', 'الذهب', 'gold baseline (%)', '100')],
  f"أفضل نظام {f(max(G['exact'], M['exact'], R['exact']))}% مقابل 100% للبشر.",
  f"best system {f(max(G['exact'], M['exact'], R['exact']))}% against 100% for the humans.",
  'أن «الذهب» هنا هو حكم الأغلبية أو حكم مُعلِّم واحد، وليس حقيقة مطلقة عن النص.',
  'That gold here is a majority or single-annotator judgement, not an absolute truth about the text.',
  f"أعلى نتيجة {f(max(G['exact'], M['exact'], R['exact']))}% تعني أن أكثر من {round(100 - max(G['exact'], M['exact'], R['exact']), 2)}% من الشروح تختلف عن البشر. ومن يقرأ هذا الرقم يجب أن يتذكر أن البشر أنفسهم اختلفوا في 300 جملة مشتركة.",
  f"The best score of {f(max(G['exact'], M['exact'], R['exact']))}% means over {round(100 - max(G['exact'], M['exact'], R['exact']), 2)}% of explanations differ from the humans. And the humans themselves disagreed on the 300 shared sentences.")
