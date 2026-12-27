from an import A, S, X, D, C, BX, f, pc
B = S['bench']
GC = B['by_gold_count']
CF = B['confusion']
PB = B['per_band']
NL = B['no_label_systems']
def band_dim(b, s, d): return PB[b][s]['per_dim'][d]

A('C01', 'errors', 'سبب واحد أسهل من سببين', 'One reason is easier than two',
  [('bench.by_gold_count.1.gpt.exact', 'جملة بسبب (%)', 'one label (%)', f(GC['1']['gpt']['exact'])), ('bench.by_gold_count.2.gpt.exact', 'جملة بسببين (%)', 'two labels (%)', f(GC['2']['gpt']['exact'])), ('bench.by_gold_count.1.n', 'جمل بسبب واحد', 'one-label sentences', f(GC['1']['n']))],
  f"{f(GC['1']['gpt']['exact'])}% عند سبب واحد مقابل {f(GC['2']['gpt']['exact'])}% عند سببين؛ الفرق {round(GC['1']['gpt']['exact'] - GC['2']['gpt']['exact'], 2)} نقطة.",
  f"{f(GC['1']['gpt']['exact'])}% with one reason against {f(GC['2']['gpt']['exact'])}% with two; a gap of {round(GC['1']['gpt']['exact'] - GC['2']['gpt']['exact'], 2)} points.",
  'أن عدد أسباب الذهب محسوب من مجموع الأكواد في الأبعاد الستة لكل جملة.',
  'That the gold reason count sums codes across the six dimensions for each sentence.',
  f"دقة GPT تنخفض من {f(GC['1']['gpt']['exact'])}% إلى {f(GC['2']['gpt']['exact'])}% بمجرد أن يصبح للجملة سببان. صعوبة المهمة ليست في تحديد السبب الواحد بل في تعداد الأسباب المتعددة.",
  f"GPT drops from {f(GC['1']['gpt']['exact'])}% to {f(GC['2']['gpt']['exact'])}% as soon as a sentence has two reasons. The difficulty is not naming one reason but enumerating several.")

A('C02', 'errors', 'ثلاثة أسباب أو أكثر: القاعدي يفشل تمامًا', 'Three reasons or more: the rule system fails completely',
  [('bench.by_gold_count.3.rule_based.exact', 'القاعدي في 3 أسباب (%)', 'rule at 3 labels (%)', f(GC['3']['rule_based']['exact'])), ('bench.by_gold_count.3.gpt.exact', 'GPT (%)', 'GPT (%)', f(GC['3']['gpt']['exact'])), ('bench.by_gold_count.3.n', 'جمل', 'sentences', f(GC['3']['n']))],
  f"على {f(GC['3']['n'])} جملة بثلاثة أسباب: القاعدي {f(GC['3']['rule_based']['exact'])}%، GPT {f(GC['3']['gpt']['exact'])}%.",
  f"on {f(GC['3']['n'])} sentences with three reasons: rule-based {f(GC['3']['rule_based']['exact'])}%, GPT {f(GC['3']['gpt']['exact'])}%.",
  'أن 15 جملة عينة صغيرة جدًا، فالنسبة تُقرأ كإشارة لا كقياس.',
  'That 15 sentences is a very small sample, so the rate is a signal rather than a measurement.',
  f"القاعدي لا يصيب أي جملة من الجمل الخمس عشرة ذات الأسباب الثلاثة، بينما يصيب GPT اثنتين. النظام الذي يعيد سببًا واحدًا لكل جملة لا يمكن أن يطابق ثلاثيًا.",
  f"The rule system hits none of the fifteen three-reason sentences while GPT hits two. A system that returns one reason per sentence cannot match a triple.")

A('C03', 'errors', 'الجمل بلا سبب: الأنظمة تخترع سببًا', 'Sentences with no reason: the systems invent one',
  [('bench.no_label_systems.gpt.empty', 'GPT يعيد فارغًا (%)', 'GPT returns empty (%)', f(NL['gpt']['empty'])), ('bench.no_label_systems.gemini.empty', 'Gemini (%)', 'Gemini (%)', f(NL['gemini']['empty'])), ('bench.no_label_systems.rule_based.empty', 'القاعدي (%)', 'rule-based (%)', f(NL['rule_based']['empty']))],
  f"من {f(NL['n'])} جملة بلا سبب في الذهب: GPT يعيد فارغًا في {f(NL['gpt']['empty'])}%، Gemini {f(NL['gemini']['empty'])}%، القاعدي {f(NL['rule_based']['empty'])}%.",
  f"of {f(NL['n'])} gold-empty sentences: GPT returns empty {f(NL['gpt']['empty'])}% of the time, Gemini {f(NL['gemini']['empty'])}%, rule {f(NL['rule_based']['empty'])}%.",
  'أن الجملة بلا سبب حالة مشروعة في الذهب، لا خطأ بيانات.',
  'That an empty gold label set is a legitimate case, not a data error.',
  f"معظم الأنظمة تخترع سببًا حيث لا سبب. هذه ليست مشكلة لغوية بل مشكلة في صياغة المهمة: النظام لم يُدرَّب على أن يقول «لا شيء».",
  f"Most systems invent a reason where gold has none. That is not a linguistic problem but a task-design one: the system was never shown that \"nothing\" is an answer.")

A('C04', 'errors', 'GPT يحذف المفردات ويضيف التركيب', 'GPT drops vocabulary and adds syntax',
  [('bench.confusion.gpt.differs', 'جمل مختلفة', 'sentences differing', f(CF['gpt']['differs'])), ('c04.drop', 'حذف المفردات', 'vocabulary dropped', f(CF['gpt']['dropped'][0][1])), ('c04.add', 'أضاف التركيب', 'syntax added', f(CF['gpt']['added'][0][1]))],
  f"في {f(CF['gpt']['differs'])} جملة اختلفت مجموعة الأبعاد: حذف المفردات {f(CF['gpt']['dropped'][0][1])} مرة وأضاف التركيب {f(CF['gpt']['added'][0][1])} مرة.",
  f"in {f(CF['gpt']['differs'])} sentences the dimension set differed: vocabulary dropped {f(CF['gpt']['dropped'][0][1])} times and syntax added {f(CF['gpt']['added'][0][1])} times.",
  'أن العدّ لكل جملة اختُلف فيها البُعد، وأن الجملة قد تُحسب في أكثر من بُعد مضاف ومحذوف.',
  'That counts cover each sentence whose dimension set differed, and one sentence can count in both an added and a dropped dimension.',
  f"نمط خطأ GPT واضح: يرى بناء الجملة ويغفل مفرداتها. حذف المفردات ({f(CF['gpt']['dropped'][0][1])}) أكثر من ضعف إضافة التركيب ({f(CF['gpt']['added'][0][1])})، وهو نمط يمكن تصحيحه بقاعدة واحدة.",
  f"GPT's error pattern is clear: it sees structure and misses vocabulary. Vocabulary drops ({f(CF['gpt']['dropped'][0][1])}) more than double syntax additions ({f(CF['gpt']['added'][0][1])}), a pattern a single rule could correct.")

A('C05', 'errors', 'Gemini يضيف المفردات', 'Gemini adds vocabulary',
  [('c05.add', 'أضاف المفردات', 'vocabulary added', f(CF['gemini']['added'][0][1])), ('c05.drop', 'حذف عدد الكلمات', 'word count dropped', f(CF['gemini']['dropped'][0][1])), ('bench.confusion.gemini.differs', 'جمل مختلفة', 'sentences differing', f(CF['gemini']['differs']))],
  f"في {f(CF['gemini']['differs'])} جملة: أضاف المفردات {f(CF['gemini']['added'][0][1])} وحذف عدد الكلمات {f(CF['gemini']['dropped'][0][1])}.",
  f"in {f(CF['gemini']['differs'])} sentences: vocabulary added {f(CF['gemini']['added'][0][1])}, word count dropped {f(CF['gemini']['dropped'][0][1])}.",
  'أن هذه عدادات أبعاد لا أكواد، فالجملة تُحسب مرة لكل بُعد مختلف.',
  'That these count dimensions rather than codes; a sentence counts once per differing dimension.',
  f"Gemini يميل إلى الإفراط: يضيف المفردات {f(CF['gemini']['added'][0][1])} مرة مقابل حذف {f(CF['gemini']['dropped'][0][1])} فقط. هذا يفسر تفوقه في التشابه الجزئي وتأخره في التطابق التام.",
  f"Gemini leans to over-production: it adds vocabulary {f(CF['gemini']['added'][0][1])} times against only {f(CF['gemini']['dropped'][0][1])} drops. That explains its partial-overlap lead and its exact-match lag.")

A('C06', 'errors', 'القاعدي يحذف التركيب', 'The rule system drops syntax',
  [('c06.drop', 'حذف التركيب', 'syntax dropped', f(CF['rule_based']['dropped'][0][1])), ('c06.add', 'أضاف المفردات', 'vocabulary added', f(CF['rule_based']['added'][0][1])), ('bench.confusion.rule_based.differs', 'جمل مختلفة', 'sentences differing', f(CF['rule_based']['differs']))],
  f"في {f(CF['rule_based']['differs'])} جملة: حذف التركيب {f(CF['rule_based']['dropped'][0][1])} وأضاف المفردات {f(CF['rule_based']['added'][0][1])}.",
  f"in {f(CF['rule_based']['differs'])} sentences: syntax dropped {f(CF['rule_based']['dropped'][0][1])}, vocabulary added {f(CF['rule_based']['added'][0][1])}.",
  'أن القاعدي يستخرج خصائص نحوية بأدوات كامل، فتوقّع إصابة التركيب أعلى لا أدنى.',
  'That the rule system extracts syntax with CAMeL tools, so syntax hits should be higher, not lower.',
  f"القاعدي يحذف التركيب {f(CF['rule_based']['dropped'][0][1])} مرة، أي أكثر من ضعف أي بُعد آخر. أدوات التحليل النحوي موجودة، فالخلل على الأرجح في ربط الخاصية المستخرجة بسبب الدليل.",
  f"The rule system drops syntax {f(CF['rule_based']['dropped'][0][1])} times, more than double any other dimension. The parsing tools exist, so the fault is likely in mapping extracted features to guideline reasons.")

A('C07', 'errors', 'أي نظام يختلف أكثر', 'Which system differs most',
  [('bench.confusion.gpt.differs', 'GPT', 'GPT', f(CF['gpt']['differs'])), ('bench.confusion.gemini.differs', 'Gemini', 'Gemini', f(CF['gemini']['differs'])), ('bench.confusion.rule_based.differs', 'القاعدي', 'rule-based', f(CF['rule_based']['differs']))],
  f"{f(CF['gpt']['differs'])} و{f(CF['gemini']['differs'])} و{f(CF['rule_based']['differs'])} من {f(X['n'])} جملة.",
  f"{f(CF['gpt']['differs'])}, {f(CF['gemini']['differs'])}, {f(CF['rule_based']['differs'])} of {f(X['n'])} sentences.",
  'أن الاختلاف هنا على مجموعة الأبعاد لا على الأكواد، فهو مقياس أخشن من التطابق التام.',
  'That difference here is in the dimension set, not the codes, so it is a coarser measure than exact match.',
  f"الأنظمة الثلاثة تختلف عن الذهب في نحو ثلث الجمل ({f(round(100*CF['rule_based']['differs']/X['n'],1))}% إلى {f(round(100*CF['gpt']['differs']/X['n'],1))}%). الفروق بينها صغيرة، والفجوة الحقيقية بينها وبين البشر.",
  f"All three differ from gold on about a third of sentences ({f(round(100*CF['rule_based']['differs']/X['n'],1))}% to {f(round(100*CF['gpt']['differs']/X['n'],1))}%). The differences among them are small; the real gap is to the humans.")

A('C08', 'errors', 'أين تضعف المفردات في الأنظمة', 'Where vocabulary weakens in the systems',
  [('c08.b1', 'GPT مفردات 1-6 (%)', 'GPT vocabulary 1-6 (%)', f(band_dim('b1','gpt','vocabulary'))), ('c08.b3', 'GPT مفردات 10-12 (%)', 'GPT vocabulary 10-12 (%)', f(band_dim('b3','gpt','vocabulary'))), ('c08.b4', 'GPT مفردات 13-15 (%)', 'GPT vocabulary 13-15 (%)', f(band_dim('b4','gpt','vocabulary')))],
  f"مفردات GPT: {f(band_dim('b1','gpt','vocabulary'))}% في 1-6، {f(band_dim('b3','gpt','vocabulary'))}% في 10-12، {f(band_dim('b4','gpt','vocabulary'))}% في 13-15.",
  f"GPT vocabulary: {f(band_dim('b1','gpt','vocabulary'))}% at 1-6, {f(band_dim('b3','gpt','vocabulary'))}% at 10-12, {f(band_dim('b4','gpt','vocabulary'))}% at 13-15.",
  'أن الدقة هنا تعني تطابق أكواد بُعد المفردات تحديدًا، وليس دقة النظام الكلية.',
  'That accuracy here means the vocabulary dimension codes match exactly, not overall system accuracy.',
  f"دقة بُعد المفردات تتراوح بين {f(band_dim('b1','gpt','vocabulary'))}% و{f(band_dim('b3','gpt','vocabulary'))}%، وهي أدنى من دقة بُعد الإملاء في كل الكتل. المفردات هي البُعد الذي يخطئ فيه النظام أكثر رغم أنه الأكثر ذكرًا في الذهب.",
  f"Vocabulary accuracy ranges from {f(band_dim('b1','gpt','vocabulary'))}% to {f(band_dim('b3','gpt','vocabulary'))}%, below spelling accuracy in every band. Vocabulary is where the system errs most even though gold cites it most.")

A('C09', 'errors', 'التركيب في المستويات الدنيا', 'Syntax at the low levels',
  [('c09.b1', 'GPT تركيب 1-6 (%)', 'GPT syntax 1-6 (%)', f(band_dim('b1','gpt','syntax'))), ('c09.b5', 'GPT تركيب 16-19 (%)', 'GPT syntax 16-19 (%)', f(band_dim('b5','gpt','syntax'))), ('c09.rule_b4', 'القاعدي 13-15 (%)', 'rule 13-15 (%)', f(band_dim('b4','rule_based','syntax')))],
  f"تركيب GPT: {f(band_dim('b1','gpt','syntax'))}% في 1-6 و{f(band_dim('b5','gpt','syntax'))}% في 16-19؛ والقاعدي {f(band_dim('b4','rule_based','syntax'))}% في 13-15.",
  f"GPT syntax: {f(band_dim('b1','gpt','syntax'))}% at 1-6 and {f(band_dim('b5','gpt','syntax'))}% at 16-19; rule-based {f(band_dim('b4','rule_based','syntax'))}% at 13-15.",
  'أن الجمل القصيرة في الكتلة الأولى تجعل غياب كود التركيب هو الجواب الشائع.',
  'That short sentences in the first band make the absence of a syntax code the common answer.',
  f"دقة التركيب تتحسن مع الصعود ({f(band_dim('b1','gpt','syntax'))}% ثم {f(band_dim('b5','gpt','syntax'))}%). في الكتلة الدنيا يكون الاتفاق على الغياب، وفي العليا على الحضور، وكلاهما أسهل من التمييز بين أسباب متشابهة.",
  f"Syntax accuracy improves going up ({f(band_dim('b1','gpt','syntax'))}% then {f(band_dim('b5','gpt','syntax'))}%). The low band agrees on absence and the high band on presence, both easier than telling similar reasons apart.")

A('C10', 'errors', 'الإملاء: نجاح سهل', 'Spelling: a cheap win',
  [('c10.b1', 'GPT إملاء 1-6 (%)', 'GPT spelling 1-6 (%)', f(band_dim('b1','gpt','spelling'))), ('c10.b5', 'GPT إملاء 16-19 (%)', 'GPT spelling 16-19 (%)', f(band_dim('b5','gpt','spelling'))), ('x.dim_share.spelling', 'حضور الإملاء (%)', 'spelling presence (%)', f(X['dim_share']['spelling']))],
  f"دقة الإملاء {f(band_dim('b1','gpt','spelling'))}% في 1-6 و{f(band_dim('b5','gpt','spelling'))}% في 16-19، مع حضور {f(X['dim_share']['spelling'])}% فقط.",
  f"spelling accuracy {f(band_dim('b1','gpt','spelling'))}% at 1-6 and {f(band_dim('b5','gpt','spelling'))}% at 16-19, with only {f(X['dim_share']['spelling'])}% presence.",
  'أن معظم الجمل لا تحمل كود إملاء، فالاتفاق فيها اتفاق على الغياب.',
  'That most sentences carry no spelling code, so agreement there is agreement on absence.',
  f"الإملاء يتجاوز {f(band_dim('b5','gpt','spelling'))}% في الكتلة العليا، لكن {f(X['dim_share']['spelling'])}% فقط من الجمل لها كود إملائي. لا يجوز تقديم هذا الرقم كدليل على فهم النظام للإملاء.",
  f"Spelling exceeds {f(band_dim('b5','gpt','spelling'))}% in the top band, yet only {f(X['dim_share']['spelling'])}% of sentences have a spelling code. The figure is not evidence that the system understands spelling.")

A('C11', 'errors', 'الفجوة بين البُعد والسبب في الكتلة العليا', 'The dimension-reason gap in the top band',
  [('bench.per_band.b5.rule_based.exact', 'القاعدي تام (%)', 'rule exact (%)', f(PB['b5']['rule_based']['exact'])), ('bench.per_band.b5.rule_based.category', 'القاعدي بُعد (%)', 'rule category (%)', f(PB['b5']['rule_based']['category'])), ('c11.gap', 'الفجوة', 'gap (points)', f(round(PB['b5']['rule_based']['category'] - PB['b5']['rule_based']['exact'], 2)))],
  f"{f(PB['b5']['rule_based']['category'])}% − {f(PB['b5']['rule_based']['exact'])}% = {PB['b5']['rule_based']['category'] - PB['b5']['rule_based']['exact']:,.2f} نقطة.",
  f"{f(PB['b5']['rule_based']['category'])}% − {f(PB['b5']['rule_based']['exact'])}% = {PB['b5']['rule_based']['category'] - PB['b5']['rule_based']['exact']:,.2f} points.",
  'أن الكتلة العليا فيها 78 جملة، فالفجوة ثابتة بما يكفي للقراءة.',
  'That the top band holds 78 sentences, enough for the gap to be read.',
  f"في الكتلة 16-19 يصيب القاعدي البُعد في {f(PB['b5']['rule_based']['category'])}% ويصيب السبب في {f(PB['b5']['rule_based']['exact'])}% فقط. هنا يظهر أن تفصيل السبب داخل البُعد هو الحد الحقيقي للمهمة.",
  f"In the 16-19 band the rule system gets the dimension {f(PB['b5']['rule_based']['category'])}% of the time and the reason only {f(PB['b5']['rule_based']['exact'])}%. This is where the real ceiling of the task shows: naming the reason inside the dimension.")

A('C12', 'errors', 'دقة البُعد في الكتلة الوسطى', 'Dimension accuracy in the middle band',
  [('c12.gpt', 'GPT 10-12 بُعد (%)', 'GPT 10-12 category (%)', f(PB['b3']['gpt']['category'])), ('c12.gem', 'Gemini (%)', 'Gemini (%)', f(PB['b3']['gemini']['category'])), ('c12.rule', 'القاعدي (%)', 'rule (%)', f(PB['b3']['rule_based']['category']))],
  f"الكتلة 10-12: GPT {f(PB['b3']['gpt']['category'])}%، Gemini {f(PB['b3']['gemini']['category'])}%، القاعدي {f(PB['b3']['rule_based']['category'])}%.",
  f"band 10-12: GPT {f(PB['b3']['gpt']['category'])}%, Gemini {f(PB['b3']['gemini']['category'])}%, rule-based {f(PB['b3']['rule_based']['category'])}%.",
  'أن الكتلة الوسطى أكبر كتلة (721 جملة)، فنتيجتها الأكثر موثوقية بين الكتل.',
  'That the middle band is the largest (721 sentences), making its result the most reliable of the five.',
  f"في أكبر كتلة يتقدم القاعدي على النموذجين في تطابق البُعد ({f(PB['b3']['rule_based']['category'])}%). على البيانات الأكثر ثقة، القواعد الصريحة أفضل في تحديد نوع الصعوبة.",
  f"In the largest band the rule system leads both models on dimension match ({f(PB['b3']['rule_based']['category'])}%). On the most reliable data, explicit rules identify the kind of difficulty better.")

A('C13', 'errors', 'التطابق التام ينهار مع السبب الثاني', 'Exact match collapses at the second reason',
  [('c13.one', 'سبب واحد (%)', 'one reason (%)', f(GC['1']['gemini']['exact'])), ('c13.two', 'سببان (%)', 'two reasons (%)', f(GC['2']['gemini']['exact'])), ('c13.ratio', 'النسبة', 'ratio', f(round(GC['1']['gemini']['exact'] / GC['2']['gemini']['exact'], 2)))],
  f"{f(GC['1']['gemini']['exact'])} ÷ {f(GC['2']['gemini']['exact'])} = {GC['1']['gemini']['exact'] / GC['2']['gemini']['exact']:,.2f}.",
  f"{f(GC['1']['gemini']['exact'])} ÷ {f(GC['2']['gemini']['exact'])} = {GC['1']['gemini']['exact'] / GC['2']['gemini']['exact']:,.2f}.",
  'أن المقارنة على 1533 جملة بسبب واحد و230 بسببين، وكلاهما عينة كافية.',
  'That the comparison rests on 1533 one-reason and 230 two-reason sentences, both adequate samples.',
  f"دقة Gemini تنخفض إلى {f(round(100/ (GC['1']['gemini']['exact'] / GC['2']['gemini']['exact']), 0))}% من قيمتها عند إضافة سبب ثان. التطابق التام مقياس قاسٍ: أي سبب زائد يلغي الإصابة.",
  f"Gemini's accuracy falls to {f(round(100/ (GC['1']['gemini']['exact'] / GC['2']['gemini']['exact']), 0))}% of its value once a second reason appears. Exact match is a harsh measure: one extra reason voids a hit.")

A('C14', 'errors', 'كم سببًا زائدًا ينتج النظام', 'How many extra reasons a system emits',
  [('c14.added', 'أسباب مضافة (Gemini)', 'reasons added (Gemini)', f(sum(n for _, n in CF['gemini']['added']))), ('c14.dropped', 'أسباب محذوفة', 'reasons dropped', f(sum(n for _, n in CF['gemini']['dropped']))), ('x.n', 'جمل', 'sentences', f(X['n']))],
  f"{f(sum(n for _, n in CF['gemini']['added']))} إضافة مقابل {f(sum(n for _, n in CF['gemini']['dropped']))} حذفًا على {f(X['n'])} جملة.",
  f"{f(sum(n for _, n in CF['gemini']['added']))} additions against {f(sum(n for _, n in CF['gemini']['dropped']))} drops over {f(X['n'])} sentences.",
  'أن العدّ يشمل كل بُعد مختلف في الجمل التي اختلفت أبعادها فقط.',
  'That the count covers every differing dimension in the sentences whose dimension sets differed.',
  f"Gemini يضيف أكثر مما يحذف ({f(sum(n for _, n in CF['gemini']['added']))} مقابل {f(sum(n for _, n in CF['gemini']['dropped']))}). الميل للإضافة يعني أن النظام يفضّل تغطية الأسباب على دقة تعدادها.",
  f"Gemini adds more than it drops ({f(sum(n for _, n in CF['gemini']['added']))} against {f(sum(n for _, n in CF['gemini']['dropped']))}). The bias to addition means the system prefers covering reasons over counting them exactly.")

A('C15', 'errors', 'أفضل نظام يخطئ في سُدس الحالات على أحسن مستوى', 'Even the best point misses one case in six',
  [('c15.miss', 'الفاقد على أفضل مستوى (%)', 'missed at the best level (%)', f(round(100 - 88.52, 2))), ('c15.n', 'جمل المستوى 9', 'sentences at level 9', '61')],
  f"100% − 88.52% = {100 - 88.52:,.2f}% أي نحو {round(0.115*61)} جملة من 61.",
  f"100% − 88.52% = {100 - 88.52:,.2f}%, about {round(0.115*61)} of 61 sentences.",
  'أن 88.52% هي أعلى نقطة في السلم كله، لا متوسط النظام.',
  'That 88.52% is the single highest point on the ladder, not the system average.',
  f"حتى في أفضل نقطة يفوّت النظام نحو {f(round(0.115*61))} جمل من 61. لا يوجد مستوى واحد يصل فيه أي نظام إلى الكمال، وهذا يحد من أي استخدام آلي للشرح بلا مراجعة بشرية.",
  f"Even at the best point the system misses about {f(round(0.115*61))} of 61 sentences. No system reaches perfection at any level, which limits any automated use of the explanations without human review.")

A('C16', 'errors', 'أين يقع خطأ النظام: في النوع أم في العدد', 'Where the error sits: kind or count',
  [('c16.cat', 'أفضل دقة بُعد (%)', 'best category accuracy (%)', f(max(PB[b][s]['category'] for b in PB for s in ('gpt','gemini','rule_based')))), ('c16.ex', 'أفضل دقة تامة (%)', 'best exact accuracy (%)', f(max(PB[b][s]['exact'] for b in PB for s in ('gpt','gemini','rule_based')))), ('c16.diff', 'الفجوة', 'gap (points)', f(round(max(PB[b][s]['category'] for b in PB for s in ('gpt','gemini','rule_based')) - max(PB[b][s]['exact'] for b in PB for s in ('gpt','gemini','rule_based')), 2)))],
  f"{f(max(PB[b][s]['category'] for b in PB for s in ('gpt','gemini','rule_based')))}% − {f(max(PB[b][s]['exact'] for b in PB for s in ('gpt','gemini','rule_based')))}% = {max(PB[b][s]['category'] for b in PB for s in ('gpt','gemini','rule_based')) - max(PB[b][s]['exact'] for b in PB for s in ('gpt','gemini','rule_based')):,.2f} نقطة.",
  f"{f(max(PB[b][s]['category'] for b in PB for s in ('gpt','gemini','rule_based')))}% − {f(max(PB[b][s]['exact'] for b in PB for s in ('gpt','gemini','rule_based')))}% = {max(PB[b][s]['category'] for b in PB for s in ('gpt','gemini','rule_based')) - max(PB[b][s]['exact'] for b in PB for s in ('gpt','gemini','rule_based')):,.2f} points.",
  'أن هذين أفضل رقمين في كل الكتل والأنظمة، وقد يأتيان من نظامين مختلفين.',
  'That these are the best two figures across all bands and systems, possibly from different systems.',
  f"أفضل دقة بُعد في أي كتلة تبلغ {f(max(PB[b][s]['category'] for b in PB for s in ('gpt','gemini','rule_based')))}% وأفضل دقة تامة {f(max(PB[b][s]['exact'] for b in PB for s in ('gpt','gemini','rule_based')))}%. الخطأ الأكبر في النوع لا في العدد: الأنظمة تعرف أي بُعد يشتكي، وتختلف في تسمية السبب بعينه.",
  f"The best dimension accuracy in any band is {f(max(PB[b][s]['category'] for b in PB for s in ('gpt','gemini','rule_based')))}% and the best exact accuracy {f(max(PB[b][s]['exact'] for b in PB for s in ('gpt','gemini','rule_based')))}%. The bigger error is in kind, not count: systems know which dimension complains and differ on naming the exact reason.")
